from uuid import uuid4
from datetime import datetime, timedelta, timezone
import pytest

from app.models import Project, ProjectDecision, ProjectSection
from app.services.decisions import (
    create_decision,
    get_project_decisions,
    get_section_decisions,
    replace_decision,
)


@pytest.fixture
def project_with_sections(db_session):
    project = Project(key_hash=f"hash-{uuid4()}")

    sections = [
        ProjectSection(
            section_type=section_type,
            status="not_started",
            content={},
        )
        for section_type in (
            "definition",
            "feasibility",
            "technical_design",
            "scope",
            "roadmap",
        )
    ]

    project.sections = sections
    db_session.add(project)
    db_session.flush()

    return project


def test_get_project_decisions_returns_all_project_decisions(
    db_session,
    project_with_sections,
):
    project = project_with_sections
    first_section = project.sections[0]
    second_section = project.sections[1]

    decisions = [
        ProjectDecision(
            project_id=project.id,
            section_id=first_section.id,
            title="Decision 1",
            description="First decision",
        ),
        ProjectDecision(
            project_id=project.id,
            section_id=second_section.id,
            title="Decision 2",
            description="Second decision",
        ),
    ]

    db_session.add_all(decisions)
    db_session.flush()

    result = get_project_decisions(db_session, project.id)

    assert len(result) == 2
    assert {decision.title for decision in result} == {
        "Decision 1",
        "Decision 2",
    }


def test_get_project_decisions_returns_empty_list(
    db_session,
    project_with_sections,
):
    result = get_project_decisions(
        db_session,
        project_with_sections.id,
    )

    assert result == []

def test_get_project_decisions_returns_chronological_order(
    db_session,
    project_with_sections,
):
    project = project_with_sections
    section = project.sections[0]

    first_date = datetime(2026, 1, 1, tzinfo=timezone.utc)

    first = ProjectDecision(
        project_id=project.id,
        section_id=section.id,
        title="First",
        description="First decision",
        created_at=first_date,
    )
    second = ProjectDecision(
        project_id=project.id,
        section_id=section.id,
        title="Second",
        description="Second decision",
        created_at=first_date + timedelta(seconds=1),
    )

    db_session.add_all([first, second])
    db_session.flush()

    result = get_project_decisions(db_session, project.id)

    assert [decision.id for decision in result] == [
        first.id,
        second.id,
    ]

def test_get_project_decisions_does_not_return_other_projects(
    db_session,
    project_with_sections,
):
    project = project_with_sections
    other_project = Project(key_hash=f"hash-{uuid4()}")
    other_section = ProjectSection(
        section_type="definition",
        content={},
    )

    other_project.sections.append(other_section)
    db_session.add(other_project)
    db_session.flush()

    db_session.add(
        ProjectDecision(
            project_id=other_project.id,
            section_id=other_section.id,
            title="Other project",
            description="Other project decision",
        )
    )
    db_session.flush()

    result = get_project_decisions(db_session, project.id)

    assert result == []


def test_get_section_decisions_returns_only_requested_section(
    db_session,
    project_with_sections,
):
    project = project_with_sections
    first_section = project.sections[0]
    second_section = project.sections[1]

    db_session.add_all(
        [
            ProjectDecision(
                project_id=project.id,
                section_id=first_section.id,
                title="Definition decision",
                description="Definition",
            ),
            ProjectDecision(
                project_id=project.id,
                section_id=second_section.id,
                title="Feasibility decision",
                description="Feasibility",
            ),
        ]
    )
    db_session.flush()

    result = get_section_decisions(
        db_session,
        project.id,
        first_section.id,
    )

    assert len(result) == 1
    assert result[0].title == "Definition decision"


def test_get_section_decisions_returns_empty_list(
    db_session,
    project_with_sections,
):
    project = project_with_sections

    result = get_section_decisions(
        db_session,
        project.id,
        project.sections[0].id,
    )

    assert result == []


def test_get_section_decisions_does_not_return_other_projects(
    db_session,
    project_with_sections,
):
    project = project_with_sections
    other_project = Project(key_hash=f"hash-{uuid4()}")
    other_section = ProjectSection(
        section_type="definition",
        content={},
    )

    other_project.sections.append(other_section)
    db_session.add(other_project)
    db_session.flush()

    db_session.add(
        ProjectDecision(
            project_id=other_project.id,
            section_id=other_section.id,
            title="Other project",
            description="Other project decision",
        )
    )
    db_session.flush()

    result = get_section_decisions(
        db_session,
        project.id,
        other_section.id,
    )

    assert result == []


def test_create_decision_creates_active_decision(
    db_session,
    project_with_sections,
):
    project = project_with_sections
    section = project.sections[0]

    decision = create_decision(
        db_session,
        project.id,
        section.id,
        "Use FastAPI",
        "The backend will use FastAPI.",
    )

    db_session.flush()

    assert decision is not None
    assert decision.project_id == project.id
    assert decision.section_id == section.id
    assert decision.title == "Use FastAPI"
    assert decision.description == "The backend will use FastAPI."
    assert decision.status == "active"


def test_create_decision_returns_none_for_missing_section(
    db_session,
    project_with_sections,
):
    decision = create_decision(
        db_session,
        project_with_sections.id,
        uuid4(),
        "Invalid decision",
        "This section does not exist.",
    )

    assert decision is None


def test_create_decision_does_not_use_another_project_section(
    db_session,
    project_with_sections,
):
    project = project_with_sections
    other_project = Project(key_hash=f"hash-{uuid4()}")
    other_section = ProjectSection(
        section_type="definition",
        content={},
    )

    other_project.sections.append(other_section)
    db_session.add(other_project)
    db_session.flush()

    decision = create_decision(
        db_session,
        project.id,
        other_section.id,
        "Invalid decision",
        "This section belongs to another project.",
    )

    assert decision is None


def test_replace_decision_marks_previous_and_creates_replacement(
    db_session,
    project_with_sections,
):
    project = project_with_sections
    section = project.sections[0]

    previous = ProjectDecision(
        project_id=project.id,
        section_id=section.id,
        title="Use Flask",
        description="Previous decision",
    )

    db_session.add(previous)
    db_session.flush()

    replacement = replace_decision(
        db_session,
        project.id,
        previous.id,
        "Use FastAPI",
        "Replacement decision",
    )

    db_session.flush()

    assert previous.status == "replaced"
    assert replacement is not None
    assert replacement.id != previous.id
    assert replacement.project_id == project.id
    assert replacement.section_id == section.id
    assert replacement.title == "Use FastAPI"
    assert replacement.description == "Replacement decision"
    assert replacement.status == "active"


def test_replace_decision_preserves_previous_decision_in_history(
    db_session,
    project_with_sections,
):
    project = project_with_sections
    section = project.sections[0]

    previous = ProjectDecision(
        project_id=project.id,
        section_id=section.id,
        title="Previous",
        description="Original decision",
    )

    db_session.add(previous)
    db_session.flush()

    replace_decision(
        db_session,
        project.id,
        previous.id,
        "Replacement",
        "New decision",
    )
    db_session.flush()

    result = get_project_decisions(db_session, project.id)

    assert len(result) == 2
    assert previous in result
    assert previous.status == "replaced"


def test_replace_decision_rejects_already_replaced_decision(
    db_session,
    project_with_sections,
):
    project = project_with_sections
    section = project.sections[0]

    previous = ProjectDecision(
        project_id=project.id,
        section_id=section.id,
        title="Previous",
        description="Original decision",
        status="replaced",
    )

    db_session.add(previous)
    db_session.flush()

    with pytest.raises(
        ValueError,
        match="Only active decisions can be replaced.",
    ):
        replace_decision(
            db_session,
            project.id,
            previous.id,
            "Replacement",
            "New decision",
        )


def test_replace_decision_returns_none_for_missing_decision(
    db_session,
    project_with_sections,
):
    replacement = replace_decision(
        db_session,
        project_with_sections.id,
        uuid4(),
        "Replacement",
        "New decision",
    )

    assert replacement is None


def test_replace_decision_does_not_modify_another_project(
    db_session,
    project_with_sections,
):
    project = project_with_sections
    other_project = Project(key_hash=f"hash-{uuid4()}")
    other_section = ProjectSection(
        section_type="definition",
        content={},
    )

    other_project.sections.append(other_section)
    db_session.add(other_project)
    db_session.flush()

    previous = ProjectDecision(
        project_id=other_project.id,
        section_id=other_section.id,
        title="Other project",
        description="Original decision",
    )

    db_session.add(previous)
    db_session.flush()

    replacement = replace_decision(
        db_session,
        project.id,
        previous.id,
        "Replacement",
        "New decision",
    )

    assert replacement is None
    assert previous.status == "active"