import pytest
from sqlalchemy import select, text
from sqlalchemy.exc import IntegrityError
from app.models import ChangeProposal, Project

def test_create_change_proposal(db_session):
    project = Project(key_hash="test_change_proposal_key")
    db_session.add(project)
    db_session.flush()

    proposal = ChangeProposal(
        project=project,
        content={
            "section": "technical_design",
            "field": "database",
            "current_value": "PostgreSQL",
            "proposed_value": "SQLite",
        },
    )
    db_session.add(proposal)
    db_session.flush()

    saved_proposal = db_session.execute(
        select(ChangeProposal).where(
            ChangeProposal.id == proposal.id
        )
    ).scalar_one()

    assert saved_proposal.project_id == project.id
    assert saved_proposal.content["section"] == "technical_design"
    assert saved_proposal.content["field"] == "database"
    assert saved_proposal.content["current_value"] == "PostgreSQL"
    assert saved_proposal.content["proposed_value"] == "SQLite"
    assert saved_proposal.status == "pending"
    assert saved_proposal.created_at is not None
    assert saved_proposal.updated_at is not None

def test_change_proposal_bidirectional_relationship(db_session):
    project = Project(key_hash="test_proposal_relationship_key")
    db_session.add(project)
    db_session.flush()

    proposal = ChangeProposal(
        project=project,
        content={"description": "Propuesta de prueba."},
    )
    db_session.add(proposal)
    db_session.flush()

    assert proposal.project is project
    assert proposal in project.change_proposals

def test_change_proposal_rejects_invalid_status(db_session):
    project = Project(key_hash="test_invalid_proposal_status_key")
    db_session.add(project)
    db_session.flush()

    proposal = ChangeProposal(
        project=project,
        content={"description": "Propuesta con estado inválido."},
        status="invalid",
    )
    db_session.add(proposal)

    with pytest.raises(IntegrityError):
        db_session.flush()

    db_session.rollback()

def test_update_change_proposal(db_session):
    project = Project(key_hash="test_update_proposal_key")
    db_session.add(project)
    db_session.flush()

    proposal = ChangeProposal(
        project=project,
        content={
            "section": "technical_design",
            "proposed_value": "PostgreSQL",
        },
    )
    db_session.add(proposal)
    db_session.flush()

    proposal.content = {
        "section": "technical_design",
        "proposed_value": "PostgreSQL",
        "reason": "Mejor adaptación a los requisitos.",
    }
    proposal.status = "accepted"
    db_session.flush()

    saved_proposal = db_session.execute(
        select(ChangeProposal).where(
            ChangeProposal.id == proposal.id
        )
    ).scalar_one()

    assert saved_proposal.content["proposed_value"] == "PostgreSQL"
    assert saved_proposal.content["reason"] == (
        "Mejor adaptación a los requisitos."
    )
    assert saved_proposal.status == "accepted"

def test_change_proposal_preserves_nested_json(db_session):
    project = Project(key_hash="test_nested_proposal_key")
    db_session.add(project)
    db_session.flush()

    proposal = ChangeProposal(
        project=project,
        content={
            "change": {
                "section": "scope",
                "field": "features",
            },
            "alternatives": [
                {"name": "Option A", "selected": True},
                {"name": "Option B", "selected": False},
            ],
        },
    )
    db_session.add(proposal)
    db_session.flush()

    saved_proposal = db_session.execute(
        select(ChangeProposal).where(
            ChangeProposal.id == proposal.id
        )
    ).scalar_one()

    assert saved_proposal.content["change"]["section"] == "scope"
    assert saved_proposal.content["alternatives"][0]["selected"] is True
    assert saved_proposal.content["alternatives"][1]["name"] == "Option B"

def test_change_proposal_rejects_null_content(db_session):
    project = Project(key_hash="test_null_proposal_content_key")
    db_session.add(project)
    db_session.flush()

    with pytest.raises(IntegrityError):
        db_session.execute(
            text("""
                INSERT INTO change_proposals (project_id, content)
                VALUES (:project_id, NULL)
            """),
            {"project_id": project.id},
        )

    db_session.rollback()

def test_change_proposal_rejects_non_object_json_content(db_session):
    project = Project(key_hash="test_non_object_proposal_content_key")
    db_session.add(project)
    db_session.flush()

    with pytest.raises(IntegrityError):
        db_session.execute(
            text("""
                INSERT INTO change_proposals (project_id, content)
                VALUES (:project_id, '[]'::jsonb)
            """),
            {"project_id": project.id},
        )

    db_session.rollback()

def test_project_deletion_cascades_to_change_proposals(db_session):
    project = Project(key_hash="test_proposal_cascade_key")
    db_session.add(project)
    db_session.flush()

    proposal = ChangeProposal(
        project=project,
        content={"description": "Propuesta que debe eliminarse."},
    )
    db_session.add(proposal)
    db_session.flush()

    proposal_id = proposal.id

    db_session.delete(project)
    db_session.flush()

    remaining_proposal = db_session.execute(
        select(ChangeProposal.id).where(
            ChangeProposal.id == proposal_id
        )
    ).scalar_one_or_none()

    assert remaining_proposal is None
