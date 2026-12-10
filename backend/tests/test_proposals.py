from uuid import uuid4

import pytest

from app.models import ChangeProposal, Project, ProjectSection
from app.proposal_schemas import ChangeProposalInput
from app.services.proposals import create_change_proposal

def test_create_change_proposal(db_session):
    project = Project(key_hash=f"test-{uuid4().hex}")
    section = ProjectSection(
        section_type="technical_design",
        content={"database": "SQLite"},
    )
    project.sections = [section]

    db_session.add(project)
    db_session.flush()

    proposal_data = ChangeProposalInput(
        section="technical_design",
        field="database",
        proposed_value="PostgreSQL",
        reason="Mejor adaptación a los requisitos.",
    )

    proposal = create_change_proposal(
        db_session,
        project.id,
        proposal_data,
    )

    db_session.flush()

    assert isinstance(proposal, ChangeProposal)
    assert proposal.project_id == project.id
    assert proposal.content == {
        "section": "technical_design",
        "field": "database",
        "current_value": "SQLite",
        "proposed_value": "PostgreSQL",
        "reason": "Mejor adaptación a los requisitos.",
    }
    assert proposal.status == "pending"

def test_create_change_proposal_rejects_unknown_field(db_session):
    project = Project(key_hash=f"test-{uuid4().hex}")
    project.sections = [
        ProjectSection(
            section_type="technical_design",
            content={"database": "SQLite"},
        )
    ]

    db_session.add(project)
    db_session.flush()

    proposal_data = ChangeProposalInput(
        section="technical_design",
        field="invented_field",
        proposed_value="Anything",
        reason="Test invalid field.",
    )

    with pytest.raises(
        ValueError,
        match="proposed field does not exist",
    ):
        create_change_proposal(
            db_session,
            project.id,
            proposal_data,
        )


def test_create_change_proposal_rejects_invalid_value_type(db_session):
    project = Project(key_hash=f"test-{uuid4().hex}")
    project.sections = [
        ProjectSection(
            section_type="technical_design",
            content={"database": "SQLite"},
        )
    ]

    db_session.add(project)
    db_session.flush()

    proposal_data = ChangeProposalInput(
        section="technical_design",
        field="database",
        proposed_value=["PostgreSQL", "SQLite"],
        reason="Test invalid value type.",
    )

    with pytest.raises(
        ValueError,
        match="proposed value is invalid",
    ):
        create_change_proposal(
            db_session,
            project.id,
            proposal_data,
        )


def test_create_change_proposal_returns_none_for_missing_section(
    db_session,
):
    project = Project(key_hash=f"test-{uuid4().hex}")
    db_session.add(project)
    db_session.flush()

    proposal_data = ChangeProposalInput(
        section="technical_design",
        field="database",
        proposed_value="PostgreSQL",
        reason="Test missing section.",
    )

    proposal = create_change_proposal(
        db_session,
        project.id,
        proposal_data,
    )

    assert proposal is None


def test_create_change_proposal_serializes_nested_roadmap_values(
    db_session,
):
    project = Project(key_hash=f"test-{uuid4().hex}")
    project.sections = [
        ProjectSection(
            section_type="roadmap",
            content={"phases": []},
        )
    ]

    db_session.add(project)
    db_session.flush()

    proposal_data = ChangeProposalInput(
        section="roadmap",
        field="phases",
        proposed_value=[
            {
                "name": "Fase 1",
                "tasks": [
                    {"name": "Crear API", "status": "pending"}
                ],
            }
        ],
        reason="Organizar el desarrollo inicial.",
    )

    proposal = create_change_proposal(
        db_session,
        project.id,
        proposal_data,
    )

    assert proposal.content["proposed_value"] == [
        {
            "name": "Fase 1",
            "description": None,
            "tasks": [
                {"name": "Crear API", "status": "pending"}
            ],
            "status": "pending",
        }
    ]
