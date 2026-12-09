
from uuid import UUID
from datetime import datetime, timezone
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models import Message, ProjectSection


def create_message(
    db: Session,
    project_id: UUID,
    section_id: UUID,
    role: str,
    content: str,
) -> Message | None:
    if role not in ("user", "agent"):
        raise ValueError("Invalid message role.")

    section_statement = select(ProjectSection).where(
        ProjectSection.id == section_id,
        ProjectSection.project_id == project_id,
    )
    section = db.scalar(section_statement)

    if section is None:
        return None

    message = Message(
        project_id=project_id,
        section_id=section_id,
        role=role,
        content=content,
        created_at=datetime.now(timezone.utc),
    )

    db.add(message)

    return message



def get_section_messages(
    db: Session,
    project_id: UUID,
    section_id: UUID,
    limit: int | None = None,
) -> list[Message]:
    if limit is not None and limit <= 0:
        raise ValueError("The message limit must be positive.")

    statement = (
        select(Message)
        .where(
            Message.project_id == project_id,
            Message.section_id == section_id,
        )
        .order_by(Message.created_at.desc(), Message.id.desc())
    )

    if limit is not None:
        statement = statement.limit(limit)

    messages = list(db.scalars(statement).all())

    return list(reversed(messages))
