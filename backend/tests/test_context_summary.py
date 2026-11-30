from sqlalchemy import select
import pytest
from sqlalchemy.exc import IntegrityError
from app.models import ContextSummary, Project


def test_create_context_summary(db_session):
    project = Project(key_hash="test_context_summary_key")
    db_session.add(project)
    db_session.flush()

    summary = ContextSummary(
        project=project,
        content="El proyecto consiste en crear una aplicación de gestión.",
    )
    db_session.add(summary)
    db_session.flush()

    saved_summary = db_session.scalar(
        select(ContextSummary).where(
            ContextSummary.id == summary.id
        )
    )

    assert saved_summary is not None
    assert saved_summary.project_id == project.id
    assert saved_summary.content == (
        "El proyecto consiste en crear una aplicación de gestión."
    )
    assert saved_summary.created_at is not None
    assert saved_summary.updated_at is not None

def test_project_cannot_have_multiple_context_summaries(db_session):
    project = Project(key_hash="test_multiple_summaries_key")
    db_session.add(project)
    db_session.flush()

    first_summary = ContextSummary(
        project=project,
        content="Primer resumen.",
    )
    second_summary = ContextSummary(
        project_id=project.id,
        content="Segundo resumen.",
    )

    db_session.add(first_summary)
    db_session.flush()

    db_session.add(second_summary)

    with pytest.raises(IntegrityError):
        db_session.flush()

    db_session.rollback()

def test_project_deletion_cascades_to_context_summary(db_session):
    project = Project(key_hash="test_summary_cascade_key")
    db_session.add(project)
    db_session.flush()

    summary = ContextSummary(
        project=project,
        content="Resumen que debe eliminarse.",
    )
    db_session.add(summary)
    db_session.flush()

    summary_id = summary.id

    db_session.delete(project)
    db_session.flush()

    remaining_summary = db_session.execute(
        select(ContextSummary.id).where(
            ContextSummary.id == summary_id
        )
    ).scalar_one_or_none()

    assert remaining_summary is None

def test_update_context_summary(db_session):
    project = Project(key_hash="test_update_summary_key")
    db_session.add(project)
    db_session.flush()

    summary = ContextSummary(
        project=project,
        content="El proyecto utiliza React.",
    )
    db_session.add(summary)
    db_session.flush()

    summary.content = "El proyecto utiliza React y FastAPI."
    db_session.flush()

    saved_summary = db_session.execute(
        select(ContextSummary).where(
            ContextSummary.id == summary.id
        )
    ).scalar_one()

    assert saved_summary.content == (
        "El proyecto utiliza React y FastAPI."
    )