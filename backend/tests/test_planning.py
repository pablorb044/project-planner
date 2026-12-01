from uuid import uuid4

import pytest

from app.models import Project, ProjectSection
from pydantic import ValidationError

from app.services.planning import (
    get_all_sections,
    get_section,
    update_section,
)

@pytest.fixture
def project_with_sections(db_session):
    project = Project(key_hash=f"test-{uuid4().hex}")

    section_types = [
        "definition",
        "feasibility",
        "technical_design",
        "scope",
        "roadmap",
    ]

    project.sections = [
        ProjectSection(section_type=section_type)
        for section_type in section_types
    ]

    db_session.add(project)
    db_session.flush()

    return project


def test_get_section_returns_requested_section(
    db_session,
    project_with_sections,
):
    section = get_section(
        db_session,
        project_with_sections.id,
        "feasibility",
    )

    assert section is not None
    assert section.section_type == "feasibility"
    assert section.project_id == project_with_sections.id


def test_get_section_returns_none_for_missing_project(
    db_session,
):
    section = get_section(
        db_session,
        uuid4(),
        "definition",
    )

    assert section is None


def test_get_section_rejects_unknown_section_type(
    db_session,
    project_with_sections,
):
    with pytest.raises(ValueError, match="Unknown section type"):
        get_section(
            db_session,
            project_with_sections.id,
            "unknown",
        )


def test_get_all_sections_returns_all_five_sections(
    db_session,
    project_with_sections,
):
    sections = get_all_sections(
        db_session,
        project_with_sections.id,
    )

    assert len(sections) == 5


def test_get_all_sections_returns_sections_in_expected_order(
    db_session,
    project_with_sections,
):
    sections = get_all_sections(
        db_session,
        project_with_sections.id,
    )

    assert [section.section_type for section in sections] == [
        "definition",
        "feasibility",
        "technical_design",
        "scope",
        "roadmap",
    ]


def test_get_all_sections_returns_empty_list_for_missing_project(
    db_session,
):
    sections = get_all_sections(
        db_session,
        uuid4(),
    )

    assert sections == []

def test_update_section_preserves_unchanged_fields(
    db_session,
    project_with_sections,
):
    section = get_section(
        db_session,
        project_with_sections.id,
        "definition",
    )

    section.content = {
        "name": "PROJECT PLANNER",
        "problem": "Organizar proyectos",
        "target_audience": "Desarrolladores",
    }

    updated_section = update_section(
        db_session,
        project_with_sections.id,
        "definition",
        {"name": "PROJECT PLANNER 2"},
    )

    assert updated_section.content == {
        "name": "PROJECT PLANNER 2",
        "problem": "Organizar proyectos",
        "target_audience": "Desarrolladores",
        "objectives": [],
        "general_features": [],
    }


def test_update_section_can_clear_nullable_field(
    db_session,
    project_with_sections,
):
    section = get_section(
        db_session,
        project_with_sections.id,
        "feasibility",
    )

    section.content = {"budget": "100 €"}

    updated_section = update_section(
        db_session,
        project_with_sections.id,
        "feasibility",
        {"budget": None},
    )

    assert updated_section.content["budget"] is None


def test_update_section_preserves_zero_budget(
    db_session,
    project_with_sections,
):
    updated_section = update_section(
        db_session,
        project_with_sections.id,
        "feasibility",
        {"budget": "0 €"},
    )

    assert updated_section.content["budget"] == "0 €"


def test_update_section_rejects_invalid_data(
    db_session,
    project_with_sections,
):
    section = get_section(
        db_session,
        project_with_sections.id,
        "definition",
    )

    original_content = {"name": "PROJECT PLANNER"}
    section.content = original_content.copy()

    with pytest.raises(ValidationError):
        update_section(
            db_session,
            project_with_sections.id,
            "definition",
            {"objectives": ["", "Objetivo válido"]},
        )

    assert section.content == original_content


def test_update_section_returns_none_for_missing_project(
    db_session,
):
    updated_section = update_section(
        db_session,
        uuid4(),
        "definition",
        {"name": "PROJECT PLANNER"},
    )

    assert updated_section is None

def test_update_section_changes_not_started_to_in_progress(
    db_session,
    project_with_sections,
):
    updated_section = update_section(
        db_session,
        project_with_sections.id,
        "definition",
        {"name": "PROJECT PLANNER"},
    )

    assert updated_section.status == "in_progress"


def test_update_section_preserves_in_progress_status(
    db_session,
    project_with_sections,
):
    section = get_section(
        db_session,
        project_with_sections.id,
        "definition",
    )
    section.status = "in_progress"

    updated_section = update_section(
        db_session,
        project_with_sections.id,
        "definition",
        {"name": "PROJECT PLANNER"},
    )

    assert updated_section.status == "in_progress"


def test_update_section_preserves_completed_status(
    db_session,
    project_with_sections,
):
    section = get_section(
        db_session,
        project_with_sections.id,
        "definition",
    )
    section.status = "completed"

    updated_section = update_section(
        db_session,
        project_with_sections.id,
        "definition",
        {"name": "PROJECT PLANNER"},
    )

    assert updated_section.status == "completed"

def test_update_section_does_not_modify_another_project(
    db_session,
    project_with_sections,
):
    other_project = Project(key_hash=f"test-{uuid4().hex}")
    other_project.sections = [
        ProjectSection(section_type="definition")
    ]

    db_session.add(other_project)
    db_session.flush()

    original_section = get_section(
        db_session,
        other_project.id,
        "definition",
    )

    updated_section = update_section(
        db_session,
        project_with_sections.id,
        "definition",
        {"name": "PROJECT PLANNER"},
    )

    assert updated_section is not None
    assert original_section.content == {}
    assert original_section.status == "not_started"

def test_update_section_persists_content_and_status(
    db_session,
    project_with_sections,
):
    updated_section = update_section(
        db_session,
        project_with_sections.id,
        "definition",
        {"name": "PROJECT PLANNER"},
    )

    section_id = updated_section.id

    db_session.flush()
    db_session.expire(updated_section)

    recovered_section = db_session.get(ProjectSection, section_id)

    assert recovered_section.content["name"] == "PROJECT PLANNER"
    assert recovered_section.status == "in_progress"