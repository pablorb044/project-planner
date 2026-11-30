import pytest
from sqlalchemy import select, text
from app.models import Message, Project, ProjectDecision, ProjectSection
from sqlalchemy.exc import IntegrityError


def test_create_message_for_project_section(db_session):
    project = Project(key_hash="test_message_key")
    db_session.add(project)
    db_session.flush()

    section = ProjectSection(
        project=project,
        section_type="definition",
    )
    db_session.add(section)
    db_session.flush()

    message = Message(
        project=project,
        section=section,
        role="user",
        content="Quiero crear una aplicación de gestión de proyectos.",
    )
    db_session.add(message)
    db_session.flush()

    saved_message = db_session.scalar(
        select(Message).where(Message.id == message.id)
    )

    assert saved_message is not None
    assert saved_message.project_id == project.id
    assert saved_message.section_id == section.id
    assert saved_message.role == "user"
    assert saved_message.content == (
        "Quiero crear una aplicación de gestión de proyectos."
    )

def test_message_cannot_reference_section_from_another_project(db_session):
    project_a = Project(key_hash="test_message_key_a")
    project_b = Project(key_hash="test_message_key_b")

    db_session.add_all([project_a, project_b])
    db_session.flush()

    section_b = ProjectSection(
        project=project_b,
        section_type="definition",
    )
    db_session.add(section_b)
    db_session.flush()

    message = Message(
        project=project_a,
        section=section_b,
        role="user",
        content="Este mensaje no debería guardarse.",
    )

    db_session.add(message)

    with pytest.raises(IntegrityError):
        db_session.flush()

    db_session.rollback()


def test_create_project_decision(db_session):
    project = Project(key_hash="test_decision_key")
    db_session.add(project)
    db_session.flush()

    section = ProjectSection(
        project=project,
        section_type="technical_design",
    )
    db_session.add(section)
    db_session.flush()

    decision = ProjectDecision(
        project=project,
        section=section,
        title="Base de datos",
        description="Utilizar PostgreSQL como base de datos.",
    )
    db_session.add(decision)
    db_session.flush()

    saved_decision = db_session.scalar(
        select(ProjectDecision).where(
            ProjectDecision.id == decision.id
        )
    )

    assert saved_decision is not None
    assert saved_decision.project_id == project.id
    assert saved_decision.section_id == section.id
    assert saved_decision.title == "Base de datos"
    assert saved_decision.description == (
        "Utilizar PostgreSQL como base de datos."
    )
    assert saved_decision.status == "active"

def test_decision_cannot_reference_section_from_another_project(db_session):
    project_a = Project(key_hash="test_decision_key_a")
    project_b = Project(key_hash="test_decision_key_b")

    db_session.add_all([project_a, project_b])
    db_session.flush()

    section_b = ProjectSection(
        project=project_b,
        section_type="technical_design",
    )
    db_session.add(section_b)
    db_session.flush()

    decision = ProjectDecision(
        project=project_a,
        section=section_b,
        title="Base de datos",
        description="Esta decisión no debería guardarse.",
    )

    db_session.add(decision)

    with pytest.raises(IntegrityError):
        db_session.flush()

    db_session.rollback()
def test_project_decision_rejects_invalid_status(db_session):
    project = Project(key_hash="test_invalid_decision_status")
    db_session.add(project)
    db_session.flush()

    section = ProjectSection(
        project=project,
        section_type="technical_design",
    )
    db_session.add(section)
    db_session.flush()

    decision = ProjectDecision(
        project=project,
        section=section,
        title="Base de datos",
        description="Utilizar PostgreSQL.",
        status="pending",
    )

    db_session.add(decision)

    with pytest.raises(IntegrityError):
        db_session.flush()

    db_session.rollback()

def test_project_deletion_cascades_to_messages_and_decisions(db_session):
    project = Project(key_hash="test_cascade_key")
    db_session.add(project)
    db_session.flush()

    section = ProjectSection(
        project=project,
        section_type="technical_design",
    )
    db_session.add(section)
    db_session.flush()

    message = Message(
        project=project,
        section=section,
        role="user",
        content="Mensaje de prueba.",
    )
    decision = ProjectDecision(
        project=project,
        section=section,
        title="Base de datos",
        description="Utilizar PostgreSQL.",
    )

    db_session.add_all([message, decision])
    db_session.flush()

    message_id = message.id
    decision_id = decision.id

    db_session.delete(project)
    db_session.flush()

    remaining_messages = db_session.execute(
        select(Message.id).where(Message.id == message_id)
    ).scalar_one_or_none()

    remaining_decisions = db_session.execute(
        select(ProjectDecision.id).where(
            ProjectDecision.id == decision_id
        )
    ).scalar_one_or_none()

    assert remaining_messages is None
    assert remaining_decisions is None

def test_project_section_rejects_non_object_json_content(db_session):
    project = Project(key_hash="test_non_object_section_content_key")
    db_session.add(project)
    db_session.flush()

    section = ProjectSection(
        project=project,
        section_type="definition",
    )
    db_session.add(section)
    db_session.flush()

    with pytest.raises(IntegrityError):
        db_session.execute(
            text("""
                UPDATE project_sections
                SET content = '[]'::jsonb
                WHERE id = :section_id
            """),
            {"section_id": section.id},
        )

    db_session.rollback()