from unittest.mock import Mock

from pydantic_ai import Agent, RunContext
from pydantic_ai.messages import (
    ModelResponse,
    TextPart,
    ToolCallPart,
    ToolReturnPart,
)
from pydantic_ai.models.test import TestModel
from pydantic_ai.usage import RunUsage
from pydantic_ai.models.function import FunctionModel

from app.agents.dependencies import PlannerDependencies
from app.agents.tools import (
    create_change_proposal,
    get_project_information,
    register_planner_tools,
)
from app.models import Project, ProjectSection


def build_context(db_session, project_id):
    return RunContext(
        deps=PlannerDependencies(
            db=db_session,
            project_id=project_id,
        ),
        model=Mock(),
        usage=RunUsage(),
    )


def test_get_project_information_returns_requested_section(db_session):
    project = Project(key_hash="test_tool_single_section")
    db_session.add(project)
    db_session.flush()

    section = ProjectSection(
        project=project,
        section_type="definition",
    )
    section.content = {"problem": "Gestionar proyectos"}
    section.status = "in_progress"

    db_session.add(section)
    db_session.commit()

    context = build_context(db_session, project.id)

    result = get_project_information(context, "definition")

    assert result == {
        "sections": [
            {
                "section_type": "definition",
                "status": "in_progress",
                "content": {"problem": "Gestionar proyectos"},
            }
        ]
    }


def test_get_project_information_returns_all_project_sections(db_session):
    project = Project(key_hash="test_tool_all_sections")
    db_session.add(project)
    db_session.flush()

    section_types = [
        "definition",
        "feasibility",
        "technical_design",
        "scope",
        "roadmap",
    ]

    for section_type in section_types:
        section = ProjectSection(
            project=project,
            section_type=section_type,
        )
        section.content = {"example": section_type}
        section.status = "in_progress"
        db_session.add(section)

    db_session.commit()

    context = build_context(db_session, project.id)

    result = get_project_information(context)

    assert [
        section["section_type"]
        for section in result["sections"]
    ] == section_types


def test_get_project_information_cannot_access_another_project(
    db_session,
):
    project_a = Project(key_hash="test_tool_project_a")
    project_b = Project(key_hash="test_tool_project_b")

    db_session.add_all([project_a, project_b])
    db_session.flush()

    section_a = ProjectSection(
        project=project_a,
        section_type="definition",
    )
    section_a.content = {"problem": "Información del proyecto A"}

    section_b = ProjectSection(
        project=project_b,
        section_type="feasibility",
    )
    section_b.content = {"risks": "Información privada del proyecto B"}

    db_session.add_all([section_a, section_b])
    db_session.commit()

    context = build_context(db_session, project_a.id)

    result = get_project_information(context)

    assert len(result["sections"]) == 1
    assert result["sections"][0]["section_type"] == "definition"
    assert result["sections"][0]["content"] == {
        "problem": "Información del proyecto A"
    }

    missing_section = get_project_information(
        context,
        "feasibility",
    )

    assert missing_section == {
        "error": "La sección solicitada no existe."
    }

def test_planner_agent_executes_project_information_tool(db_session):
    project = Project(key_hash="test_tool_agent_execution")
    db_session.add(project)
    db_session.flush()

    section = ProjectSection(
        project=project,
        section_type="definition",
    )
    section.content = {"problem": "Gestionar proyectos"}
    section.status = "in_progress"

    db_session.add(section)
    db_session.commit()

    agent = Agent(
        TestModel(call_tools=["get_project_information"]),
        deps_type=PlannerDependencies,
    )
    register_planner_tools(agent)

    result = agent.run_sync(
        "Consulta la información de la sección definition.",
        deps=PlannerDependencies(
            db=db_session,
            project_id=project.id,
        ),
    )

    tool_returns = [
        part
        for message in result.all_messages()
        if hasattr(message, "parts")
        for part in message.parts
        if isinstance(part, ToolReturnPart)
    ]

    assert len(tool_returns) == 1
    assert "Gestionar proyectos" in str(tool_returns[0].content)


def test_create_change_proposal_tool_creates_pending_proposal(
    db_session,
):
    project = Project(key_hash="test_tool_create_proposal")
    project.sections = [
        ProjectSection(
            section_type="technical_design",
            content={"database": "SQLite"},
        )
    ]

    db_session.add(project)
    db_session.commit()

    context = build_context(db_session, project.id)

    result = create_change_proposal(
        context,
        section="technical_design",
        field="database",
        proposed_value="PostgreSQL",
        reason="Mejor adaptación a los requisitos.",
    )

    assert result["status"] == "pending"
    assert result["content"] == {
        "section": "technical_design",
        "field": "database",
        "current_value": "SQLite",
        "proposed_value": "PostgreSQL",
        "reason": "Mejor adaptación a los requisitos.",
    }
    assert "proposal_id" in result

def test_planner_agent_executes_create_change_proposal_tool(db_session):
    project = Project(key_hash="test_agent_create_proposal")
    project.sections = [
        ProjectSection(
            section_type="technical_design",
            content={"database": "SQLite"},
        )
    ]
    db_session.add(project)
    db_session.commit()

    def call_tools(messages, info):
        for message in messages:
            for part in getattr(message, "parts", []):
                if isinstance(part, ToolReturnPart):
                    return ModelResponse(
                        parts=[
                            TextPart(
                                "La propuesta de cambio se ha creado correctamente."
                            )
                        ]
                    )

        return ModelResponse(
            parts=[
                ToolCallPart(
                    "create_change_proposal",
                    args={
                        "section": "technical_design",
                        "field": "database",
                        "proposed_value": "PostgreSQL",
                        "reason": "Mejor adaptación a los requisitos.",
                    },
                )
            ]
        )

    agent = Agent(
        FunctionModel(call_tools),
        deps_type=PlannerDependencies,
    )
    register_planner_tools(agent)

    result = agent.run_sync(
        "Propón cambiar la base de datos a PostgreSQL.",
        deps=PlannerDependencies(db=db_session, project_id=project.id),
    )

    tool_returns = [
        part
        for message in result.all_messages()
        if hasattr(message, "parts")
        for part in message.parts
        if isinstance(part, ToolReturnPart)
    ]

    assert len(tool_returns) == 1
    assert "pending" in str(tool_returns[0].content)
    assert "PostgreSQL" in str(tool_returns[0].content)