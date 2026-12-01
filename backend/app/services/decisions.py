from uuid import UUID

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models import ProjectDecision, ProjectSection


def get_project_decisions(
    db: Session,
    project_id: UUID,
) -> list[ProjectDecision]:
    statement = (
        select(ProjectDecision)
        .where(ProjectDecision.project_id == project_id)
        .order_by(ProjectDecision.created_at, ProjectDecision.id)
    )

    return list(db.scalars(statement).all())


def get_section_decisions(
    db: Session,
    project_id: UUID,
    section_id: UUID,
) -> list[ProjectDecision]:
    statement = (
        select(ProjectDecision)
        .where(
            ProjectDecision.project_id == project_id,
            ProjectDecision.section_id == section_id,
        )
        .order_by(ProjectDecision.created_at, ProjectDecision.id)
    )

    return list(db.scalars(statement).all())


def create_decision(
    db: Session,
    project_id: UUID,
    section_id: UUID,
    title: str,
    description: str,
) -> ProjectDecision | None:
    section_statement = select(ProjectSection).where(
        ProjectSection.id == section_id,
        ProjectSection.project_id == project_id,
    )

    section = db.scalar(section_statement)

    if section is None:
        return None

    decision = ProjectDecision(
        project_id=project_id,
        section_id=section_id,
        title=title,
        description=description,
    )

    db.add(decision)

    return decision


def replace_decision(
    db: Session,
    project_id: UUID,
    decision_id: UUID,
    title: str,
    description: str,
) -> ProjectDecision | None:
    statement = select(ProjectDecision).where(
        ProjectDecision.id == decision_id,
        ProjectDecision.project_id == project_id,
    )

    previous_decision = db.scalar(statement)

    if previous_decision is None:
        return None

    if previous_decision.status != "active":
        raise ValueError("Only active decisions can be replaced.")

    previous_decision.status = "replaced"

    replacement = ProjectDecision(
        project_id=project_id,
        section_id=previous_decision.section_id,
        title=title,
        description=description,
    )

    db.add(replacement)

    return replacement