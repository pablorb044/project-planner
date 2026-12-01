import pytest
from pydantic import ValidationError

from app.planning_schemas import (
    Feasibility,
    ProjectDefinition,
    Roadmap,
    Scope,
    TechnicalDesign,
)


@pytest.mark.parametrize(
    "schema",
    [
        ProjectDefinition,
        Feasibility,
        TechnicalDesign,
        Scope,
        Roadmap,
    ],
)
def test_planning_schemas_accept_empty_structure(schema):
    result = schema()

    assert isinstance(result.model_dump(), dict)


def test_project_definition_accepts_valid_data():
    result = ProjectDefinition(
        name="Project Planner",
        problem="Planning software projects is difficult.",
        target_audience="Developers",
        objectives=["Improve project planning"],
        general_features=["AI planning assistant"],
    )

    assert result.name == "Project Planner"
    assert result.objectives == ["Improve project planning"]


def test_feasibility_accepts_valid_data():
    result = Feasibility(
        technical_feasibility="Technically viable",
        available_resources=["Python", "React"],
        budget="0 EUR",
        time_constraints="Part-time development",
        technical_risks=["Limited API availability"],
        limitations=["No mobile application"],
        overall_assessment="Feasible",
    )

    assert result.available_resources == ["Python", "React"]


def test_technical_design_accepts_valid_data():
    result = TechnicalDesign(
        frontend="React",
        backend="FastAPI",
        database="PostgreSQL",
        architecture="Client-server",
        external_services=["Gemini API"],
        technical_decisions=["Use SQLAlchemy"],
        technical_considerations=["Keep services modular"],
    )

    assert result.frontend == "React"
    assert result.backend == "FastAPI"


def test_scope_accepts_valid_data():
    result = Scope(
        mvp_description="A project planning assistant",
        core_features=["Structured planning", "AI conversation"],
        out_of_scope=["Mobile application"],
    )

    assert result.core_features == ["Structured planning", "AI conversation"]


def test_roadmap_accepts_valid_nested_data():
    result = Roadmap(
        phases=[
            {
                "name": "Backend",
                "description": "Implement backend services",
                "status": "in_progress",
                "tasks": [
                    {
                        "name": "Implement planning service",
                        "status": "pending",
                    }
                ],
            }
        ],
        milestones=[
            {
                "name": "Backend completed",
                "description": "Backend functionality is ready",
            }
        ],
        timeline="Three months",
    )

    assert result.phases[0].name == "Backend"
    assert result.phases[0].tasks[0].status == "pending"
    assert result.milestones[0].name == "Backend completed"


@pytest.mark.parametrize(
    "schema",
    [
        ProjectDefinition,
        Feasibility,
        TechnicalDesign,
        Scope,
        Roadmap,
    ],
)
def test_planning_schemas_reject_unknown_fields(schema):
    with pytest.raises(ValidationError):
        schema(unknown_field="unexpected")


@pytest.mark.parametrize(
    "value",
    [
        "",
        "   ",
    ],
)
def test_project_definition_rejects_empty_list_items(value):
    with pytest.raises(ValidationError):
        ProjectDefinition(objectives=[value])


@pytest.mark.parametrize(
    "value",
    [
        "",
        "   ",
    ],
)
def test_roadmap_rejects_empty_names(value):
    with pytest.raises(ValidationError):
        Roadmap(
            phases=[
                {
                    "name": value,
                }
            ]
        )


def test_roadmap_rejects_invalid_task_status():
    with pytest.raises(ValidationError):
        Roadmap(
            phases=[
                {
                    "name": "Backend",
                    "tasks": [
                        {
                            "name": "Implement service",
                            "status": "blocked",
                        }
                    ],
                }
            ]
        )


def test_roadmap_rejects_invalid_phase_status():
    with pytest.raises(ValidationError):
        Roadmap(
            phases=[
                {
                    "name": "Backend",
                    "status": "blocked",
                }
            ]
        )


def test_roadmap_rejects_tasks_without_name():
    with pytest.raises(ValidationError):
        Roadmap(
            phases=[
                {
                    "name": "Backend",
                    "tasks": [
                        {
                            "status": "pending",
                        }
                    ],
                }
            ]
        )


def test_planning_schemas_trim_string_whitespace():
    result = ProjectDefinition(
        name="  Project Planner  ",
        objectives=["  Improve planning  "],
    )

    assert result.name == "Project Planner"
    assert result.objectives == ["Improve planning"]