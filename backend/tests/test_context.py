from datetime import datetime, timedelta
from uuid import uuid4

import pytest

from app.models import ContextSummary, Message, Project, ProjectSection
from app.services.context import (
    build_agent_context,
    get_context_summary,
    save_context_summary,
)

def test_get_context_summary_returns_existing_summary(db_session):
    project = Project(key_hash=f"hash-{uuid4()}")
    db_session.add(project)
    db_session.flush()

    summary = ContextSummary(
        project_id=project.id,
        content="Resumen del proyecto.",
    )
    db_session.add(summary)
    db_session.flush()

    result = get_context_summary(db_session, project.id)

    assert result is not None
    assert result.id == summary.id
    assert result.content == "Resumen del proyecto."


def test_get_context_summary_returns_none_when_missing(db_session):
    project = Project(key_hash=f"hash-{uuid4()}")
    db_session.add(project)
    db_session.flush()

    result = get_context_summary(db_session, project.id)

    assert result is None


def test_save_context_summary_creates_new_summary(db_session):
    project = Project(key_hash=f"hash-{uuid4()}")
    db_session.add(project)
    db_session.flush()

    summary = save_context_summary(
        db_session,
        project.id,
        "Nuevo resumen del proyecto.",
    )

    db_session.flush()

    assert summary is not None
    assert summary.project_id == project.id
    assert summary.content == "Nuevo resumen del proyecto."


def test_save_context_summary_updates_existing_summary(db_session):
    project = Project(key_hash=f"hash-{uuid4()}")
    db_session.add(project)
    db_session.flush()

    original = ContextSummary(
        project_id=project.id,
        content="Resumen original.",
    )
    db_session.add(original)
    db_session.flush()

    updated = save_context_summary(
        db_session,
        project.id,
        "Resumen actualizado.",
    )

    db_session.flush()

    assert updated is not None
    assert updated.id == original.id
    assert updated.content == "Resumen actualizado."


def test_save_context_summary_does_not_create_duplicates(db_session):
    project = Project(key_hash=f"hash-{uuid4()}")
    db_session.add(project)
    db_session.flush()

    save_context_summary(
        db_session,
        project.id,
        "Primer resumen.",
    )
    db_session.flush()

    save_context_summary(
        db_session,
        project.id,
        "Segundo resumen.",
    )
    db_session.flush()

    result = get_context_summary(db_session, project.id)

    assert result is not None
    assert result.content == "Segundo resumen."


def test_save_context_summary_returns_none_for_missing_project(db_session):
    result = save_context_summary(
        db_session,
        uuid4(),
        "Resumen de un proyecto inexistente.",
    )

    assert result is None


def test_save_context_summary_persists_content(db_session):
    project = Project(key_hash=f"hash-{uuid4()}")
    db_session.add(project)
    db_session.flush()

    summary = save_context_summary(
        db_session,
        project.id,
        "Resumen persistido.",
    )
    db_session.flush()

    summary_id = summary.id

    db_session.expire(summary)

    recovered = db_session.get(ContextSummary, summary_id)

    assert recovered is not None
    assert recovered.content == "Resumen persistido."


def create_project_with_sections(db_session):
    project = Project(key_hash=f"hash-{uuid4()}")
    db_session.add(project)
    db_session.flush()

    sections = {}

    for section_type in (
        "definition",
        "feasibility",
        "technical_design",
        "scope",
        "roadmap",
    ):
        section = ProjectSection(
            project_id=project.id,
            section_type=section_type,
            status="in_progress",
            content={"example": section_type},
        )
        db_session.add(section)
        sections[section_type] = section

    db_session.flush()

    return project, sections


def test_build_agent_context_includes_sections_up_to_active_section(db_session):
    project, _ = create_project_with_sections(db_session)

    result = build_agent_context(
        db_session,
        project.id,
        "technical_design",
    )

    assert result is not None
    assert list(result["project_information"]) == [
        "definition",
        "feasibility",
        "technical_design",
    ]


def test_build_agent_context_includes_shared_summary(db_session):
    project, _ = create_project_with_sections(db_session)

    save_context_summary(
        db_session,
        project.id,
        "Resumen compartido del proyecto.",
    )
    db_session.flush()

    result = build_agent_context(
        db_session,
        project.id,
        "feasibility",
    )

    assert result["context_summary"] == "Resumen compartido del proyecto."


def test_build_agent_context_returns_none_when_summary_is_missing(db_session):
    project, _ = create_project_with_sections(db_session)

    result = build_agent_context(
        db_session,
        project.id,
        "definition",
    )

    assert result["context_summary"] is None


def test_build_agent_context_includes_only_recent_messages(db_session):
    project, sections = create_project_with_sections(db_session)
    section = sections["definition"]

    start = datetime(2026, 1, 1)

    for index in range(25):
        db_session.add(
            Message(
                project_id=project.id,
                section_id=section.id,
                role="user" if index % 2 == 0 else "agent",
                content=f"Mensaje {index}",
                created_at=start + timedelta(minutes=index),
            )
        )

    db_session.flush()

    result = build_agent_context(
        db_session,
        project.id,
        "definition",
    )

    messages = result["recent_messages"]

    assert len(messages) == 20
    assert messages[0]["content"] == "Mensaje 5"
    assert messages[-1]["content"] == "Mensaje 24"


def test_build_agent_context_returns_messages_in_chronological_order(db_session):
    project, sections = create_project_with_sections(db_session)
    section = sections["definition"]

    start = datetime(2026, 1, 1)

    for index in range(3):
        db_session.add(
            Message(
                project_id=project.id,
                section_id=section.id,
                role="user",
                content=f"Mensaje {index}",
                created_at=start + timedelta(minutes=index),
            )
        )

    db_session.flush()

    result = build_agent_context(
        db_session,
        project.id,
        "definition",
    )

    assert [
        message["content"]
        for message in result["recent_messages"]
    ] == ["Mensaje 0", "Mensaje 1", "Mensaje 2"]


def test_build_agent_context_returns_none_for_missing_active_section(db_session):
    project = Project(key_hash=f"hash-{uuid4()}")
    db_session.add(project)
    db_session.flush()

    result = build_agent_context(
        db_session,
        project.id,
        "definition",
    )

    assert result is None


@pytest.mark.parametrize("limit", [0, -1])
def test_build_agent_context_rejects_non_positive_message_limit(
    db_session,
    limit,
):
    project, _ = create_project_with_sections(db_session)

    with pytest.raises(ValueError):
        build_agent_context(
            db_session,
            project.id,
            "definition",
            recent_messages_limit=limit,
        )
