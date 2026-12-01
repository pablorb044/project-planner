from uuid import UUID

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models import ContextSummary, Project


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