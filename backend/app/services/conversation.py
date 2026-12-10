
import json
from typing import Any
from uuid import UUID

from pydantic_ai.messages import (
    ModelRequest,
    ModelResponse,
    TextPart,
    UserPromptPart,
)
from pydantic_ai import UsageLimits
from sqlalchemy.orm import Session

from app.agents.dependencies import PlannerDependencies
from app.services.context import build_agent_context
from app.services.messages import create_message
from app.services.planning import get_section


def build_message_history(recent_messages: list[dict]) -> list:
    """Convert stored messages into Pydantic AI native messages."""
    history = []

    for message in recent_messages:
        if message["role"] == "user":
            history.append(
                ModelRequest(
                    parts=[UserPromptPart(content=message["content"])]
                )
            )
        elif message["role"] == "agent":
            history.append(
                ModelResponse(
                    parts=[TextPart(content=message["content"])]
                )
            )

    return history


def create_conversation_response(
    db: Session,
    project_id: UUID,
    section_type: str,
    user_content: str,
    agent: Any = None,
) -> str:
    """Generate an agent response and persist both messages atomically."""

    if agent is None:
        from app.agents.planner import planner_agent

        agent = planner_agent

    section = get_section(db, project_id, section_type)

    if section is None:
        raise ValueError("The requested project section does not exist.")

    section_id = section.id

    context = build_agent_context(db, project_id, section_type)

    if context is None:
        raise ValueError("Could not build the project context.")

    message_history = build_message_history(context["recent_messages"])

    context_information = {
        "project_information": context["project_information"],
        "context_summary": context["context_summary"],
    }

    prompt = (
        "Contexto actual del proyecto:\n"
        f"{json.dumps(context_information, ensure_ascii=False, indent=2)}"
        "\n\nMensaje del usuario:\n"
        f"{user_content}"
    )

    # End the read-only transaction before calling the external provider.
    db.commit()

    # No database transaction remains open during the Gemini request.
    result = agent.run_sync(
        prompt,
        message_history=message_history,
        deps=PlannerDependencies(db=db, project_id=project_id),
        usage_limits=UsageLimits(
            request_limit=3,
            tool_calls_limit=2,
            output_tokens_limit=2000,
            total_tokens_limit=12000,
        ),
    )

    agent_response = result.output

    if not isinstance(agent_response, str) or not agent_response.strip():
        raise ValueError("The agent returned an invalid response.")

    # Persist both messages in one transaction.
    try:
        user_message = create_message(
            db, project_id, section_id, "user", user_content
        )

        assistant_message = create_message(
            db, project_id, section_id, "agent", agent_response
        )

        if user_message is None or assistant_message is None:
            raise RuntimeError("Could not persist the conversation messages.")

        db.commit()

    except Exception:
        db.rollback()
        raise

    return agent_response
