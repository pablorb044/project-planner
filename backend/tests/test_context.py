from uuid import uuid4

from app.models import ContextSummary, Project
from app.services.context import (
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