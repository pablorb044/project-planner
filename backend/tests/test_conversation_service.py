
from datetime import datetime, timedelta, timezone
from types import SimpleNamespace
from unittest.mock import Mock

from pydantic_ai.messages import ModelRequest, ModelResponse

from app.agents.dependencies import PlannerDependencies
from app.models import ContextSummary, Message, Project, ProjectSection
from app.services.conversation import (
    build_message_history,
    create_conversation_response,
)


def test_build_message_history_converts_user_and_agent_messages():
    messages = [
        {"role": "user", "content": "Quiero crear una aplicación."},
        {"role": "agent", "content": "¿Qué problema quieres resolver?"},
        {"role": "user", "content": "Gestionar proyectos."},
    ]

    history = build_message_history(messages)

    assert len(history) == 3
    assert isinstance(history[0], ModelRequest)
    assert isinstance(history[1], ModelResponse)
    assert isinstance(history[2], ModelRequest)

    assert history[0].parts[0].content == (
        "Quiero crear una aplicación."
    )
    assert history[1].parts[0].content == (
        "¿Qué problema quieres resolver?"
    )
    assert history[2].parts[0].content == "Gestionar proyectos."


def test_create_conversation_response_persists_both_messages(db_session):
    project = Project(key_hash="test_conversation_success")
    db_session.add(project)
    db_session.flush()

    section = ProjectSection(
        project=project,
        section_type="definition",
    )
    section.content = {
        "problem": "Gestionar proyectos de software"
    }
    section.status = "in_progress"

    db_session.add(section)
    db_session.flush()

    project_id = project.id
    section_id = section.id

    db_session.add(
        ContextSummary(
            project_id=project_id,
            content="El usuario quiere desarrollar una aplicación de gestión.",
        )
    )
    db_session.flush()

    agent = Mock()
    agent.run_sync.return_value = SimpleNamespace(
        output="¿Qué problema quieres resolver?"
    )

    response = create_conversation_response(
        db_session,
        project_id,
        "definition",
        "Quiero crear una aplicación.",
        agent=agent,
    )

    saved_messages = (
        db_session.query(Message)
        .filter_by(project_id=project_id, section_id=section_id)
        .order_by(Message.created_at, Message.id)
        .all()
    )

    assert response == "¿Qué problema quieres resolver?"
    assert len(saved_messages) == 2

    assert saved_messages[0].role == "user"
    assert saved_messages[0].content == "Quiero crear una aplicación."

    assert saved_messages[1].role == "agent"
    assert saved_messages[1].content == (
        "¿Qué problema quieres resolver?"
    )

    agent.run_sync.assert_called_once()
    deps = agent.run_sync.call_args.kwargs["deps"]

    assert isinstance(deps, PlannerDependencies)
    assert deps.db is db_session
    assert deps.project_id == project_id
    prompt = agent.run_sync.call_args.args[0]

    assert "Gestionar proyectos de software" in prompt
    assert "El usuario quiere desarrollar una aplicación de gestión." in prompt
    assert "project_information" in prompt
    assert "context_summary" in prompt
    assert "Quiero crear una aplicación." in prompt

    assert agent.run_sync.call_args.kwargs["message_history"] == []
    assert "instructions" not in agent.run_sync.call_args.kwargs
    usage_limits = agent.run_sync.call_args.kwargs["usage_limits"]

    assert usage_limits.request_limit == 3
    assert usage_limits.tool_calls_limit == 2
    assert usage_limits.output_tokens_limit == 2000
    assert usage_limits.total_tokens_limit == 12000

def test_create_conversation_response_uses_previous_messages(db_session):
    project = Project(key_hash="test_conversation_history")
    first_timestamp = datetime.now(timezone.utc)
    db_session.add(project)
    db_session.flush()

    section = ProjectSection(
        project=project,
        section_type="definition",
    )
    db_session.add(section)
    db_session.flush()

    db_session.add_all([
        Message(
            project=project,
            section=section,
            role="user",
            content="Quiero crear una aplicación.",
            created_at=first_timestamp,
        ),
        Message(
            project=project,
            section=section,
            role="agent",
            content="¿Qué problema quieres resolver?",
            created_at=first_timestamp + timedelta(seconds=1),
        ),
    ])
    db_session.flush()

    agent = Mock()
    agent.run_sync.return_value = SimpleNamespace(
        output="Entendido."
    )

    create_conversation_response(
        db_session,
        project.id,
        "definition",
        "Gestionar proyectos.",
        agent=agent,
    )

    history = agent.run_sync.call_args.kwargs["message_history"]

    assert len(history) == 2
    assert isinstance(history[0], ModelRequest)
    assert isinstance(history[1], ModelResponse)
    assert history[0].parts[0].content == (
        "Quiero crear una aplicación."
    )
    assert history[1].parts[0].content == (
        "¿Qué problema quieres resolver?"
    )


def test_create_conversation_response_does_not_persist_messages_when_agent_fails(
    db_session,
):
    project = Project(key_hash="test_conversation_agent_failure")
    db_session.add(project)
    db_session.flush()

    section = ProjectSection(
        project=project,
        section_type="definition",
    )
    db_session.add(section)
    db_session.flush()

    project_id = project.id
    section_id = section.id

    agent = Mock()
    agent.run_sync.side_effect = RuntimeError("Gemini unavailable")

    try:
        create_conversation_response(
            db_session,
            project_id,
            "definition",
            "Quiero crear una aplicación.",
            agent=agent,
        )
        assert False, "Expected the agent exception to propagate."
    except RuntimeError as error:
        assert str(error) == "Gemini unavailable"

    saved_messages = (
        db_session.query(Message)
        .filter_by(project_id=project_id, section_id=section_id)
        .all()
    )

    assert saved_messages == []
    agent.run_sync.assert_called_once()


def test_create_conversation_response_rejects_invalid_agent_output(db_session):
    project = Project(key_hash="test_conversation_invalid_output")
    db_session.add(project)
    db_session.flush()

    section = ProjectSection(
        project=project,
        section_type="definition",
    )
    db_session.add(section)
    db_session.flush()

    project_id = project.id
    section_id = section.id

    for invalid_output in ("", "   ", None, 123):
        agent = Mock()
        agent.run_sync.return_value = SimpleNamespace(
            output=invalid_output
        )

        try:
            create_conversation_response(
                db_session,
                project_id,
                "definition",
                "Quiero crear una aplicación.",
                agent=agent,
            )
            assert False, "Expected invalid agent output to be rejected."
        except ValueError as error:
            assert str(error) == "The agent returned an invalid response."

    saved_messages = (
        db_session.query(Message)
        .filter_by(project_id=project_id, section_id=section_id)
        .all()
    )

    assert saved_messages == []


def test_create_conversation_response_rolls_back_if_second_message_fails(
    db_session,
    monkeypatch,
):
    project = Project(key_hash="test_conversation_persistence_failure")
    db_session.add(project)
    db_session.flush()

    section = ProjectSection(
        project=project,
        section_type="definition",
    )
    db_session.add(section)
    db_session.flush()

    project_id = project.id
    section_id = section.id

    agent = Mock()
    agent.run_sync.return_value = SimpleNamespace(
        output="¿Qué problema quieres resolver?"
    )

    from app.services import conversation

    original_create_message = conversation.create_message
    calls = 0

    def create_message_with_failure(*args, **kwargs):
        nonlocal calls
        calls += 1

        if calls == 2:
            raise RuntimeError("Could not persist agent message.")

        return original_create_message(*args, **kwargs)

    monkeypatch.setattr(
        conversation,
        "create_message",
        create_message_with_failure,
    )

    try:
        create_conversation_response(
            db_session,
            project_id,
            "definition",
            "Quiero crear una aplicación.",
            agent=agent,
        )
        assert False, "Expected persistence exception to propagate."
    except RuntimeError as error:
        assert str(error) == "Could not persist agent message."

    saved_messages = (
        db_session.query(Message)
        .filter_by(project_id=project_id, section_id=section_id)
        .all()
    )

    assert saved_messages == []
    assert calls == 2
    agent.run_sync.assert_called_once()
