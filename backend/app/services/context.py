
from uuid import UUID

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models import ContextSummary, Project
from app.services.messages import get_section_messages
from app.services.planning import SECTION_SCHEMAS, get_all_sections, get_section


def get_context_summary(
    db: Session,
    project_id: UUID,
) -> ContextSummary | None:
    statement = select(ContextSummary).where(
        ContextSummary.project_id == project_id
    )

    return db.scalar(statement)


def save_context_summary(
    db: Session,
    project_id: UUID,
    content: str,
) -> ContextSummary | None:
    project = db.get(Project, project_id)

    if project is None:
        return None

    summary = get_context_summary(db, project_id)

    if summary is None:
        summary = ContextSummary(
            project_id=project_id,
            content=content,
        )
        db.add(summary)
    else:
        summary.content = content

    return summary


def build_agent_context(
    db: Session,
    project_id: UUID,
    section_type: str,
    recent_messages_limit: int = 20,
) -> dict | None:
    if recent_messages_limit <= 0:
        raise ValueError("The recent messages limit must be positive.")

    active_section = get_section(db, project_id, section_type)

    if active_section is None:
        return None

    section_order = {
        section_type: index
        for index, section_type in enumerate(SECTION_SCHEMAS)
    }
    active_index = section_order[section_type]

    sections = get_all_sections(db, project_id)

    project_information = {
        section.section_type: {
            "status": section.status,
            "content": section.content,
        }
        for section in sections
        if section_order[section.section_type] <= active_index
    }

    summary = get_context_summary(db, project_id)

    recent_messages = get_section_messages(
    db,
    project_id,
    active_section.id,
    limit=recent_messages_limit,
)

    return {
        "project_information": project_information,
        "context_summary": summary.content if summary else None,
        "recent_messages": [
            {
                "role": message.role,
                "content": message.content,
            }
            for message in recent_messages
        ],
    }
