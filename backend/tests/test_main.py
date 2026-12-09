
from unittest.mock import patch

from app.models import Project, ProjectSection
from app.security import hash_project_key


def create_test_project(db_session):
    access_key = "a" * 43

    project = Project(key_hash=hash_project_key(access_key))
    project.sections = [
        ProjectSection(section_type="definition"),
        ProjectSection(section_type="feasibility"),
        ProjectSection(section_type="technical_design"),
        ProjectSection(section_type="scope"),
        ProjectSection(section_type="roadmap"),
    ]

    db_session.add(project)
    db_session.commit()

    return project, access_key


def test_send_conversation_message_success(client, db_session):
    project, access_key = create_test_project(db_session)

    with patch(
        "app.main.create_conversation_response",
        return_value="¿Qué problema quieres resolver?",
    ) as mock_conversation:
        response = client.post(
            "/projects/me/conversation",
            headers={"Authorization": f"Bearer {access_key}"},
            json={
                "section_type": "definition",
                "content": "Quiero crear una aplicación.",
            },
        )

    assert response.status_code == 200
    assert response.json() == {
        "response": "¿Qué problema quieres resolver?"
    }

    mock_conversation.assert_called_once_with(
        db=db_session,
        project_id=project.id,
        section_type="definition",
        user_content="Quiero crear una aplicación.",
    )


def test_send_conversation_message_without_credentials(client):
    response = client.post(
        "/projects/me/conversation",
        json={
            "section_type": "definition",
            "content": "Quiero crear una aplicación.",
        },
    )

    assert response.status_code == 401


def test_send_conversation_message_with_invalid_credentials(
    client,
):
    response = client.post(
        "/projects/me/conversation",
        headers={"Authorization": f"Bearer {'x' * 43}"},
        json={
            "section_type": "definition",
            "content": "Quiero crear una aplicación.",
        },
    )

    assert response.status_code == 401


def test_send_conversation_message_returns_502_on_agent_failure(
    client,
    db_session,
):
    _, access_key = create_test_project(db_session)

    with patch(
        "app.main.create_conversation_response",
        side_effect=RuntimeError("Internal Gemini error"),
    ):
        response = client.post(
            "/projects/me/conversation",
            headers={"Authorization": f"Bearer {access_key}"},
            json={
                "section_type": "definition",
                "content": "Quiero crear una aplicación.",
            },
        )

    assert response.status_code == 502
    assert response.json() == {
        "detail": (
            "No se ha podido obtener una respuesta del agente. "
            "Puedes intentarlo de nuevo."
        )
    }
    assert "Internal Gemini error" not in response.text
