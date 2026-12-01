from typing import Any
from uuid import UUID
from sqlalchemy import select
from sqlalchemy.orm import Session
from app.models import ProjectSection

from app.planning_schemas import (
    Feasibility,
    ProjectDefinition,
    Roadmap,
    Scope,
    TechnicalDesign,
)


SECTION_SCHEMAS = {
    "definition": ProjectDefinition,
    "feasibility": Feasibility,
    "technical_design": TechnicalDesign,
    "scope": Scope,
    "roadmap": Roadmap,
}


def get_section(
    db: Session,
    project_id: UUID,
    section_type: str,
) -> ProjectSection | None:
    if section_type not in SECTION_SCHEMAS:
        raise ValueError(f"Unknown section type: {section_type}")

    statement = select(ProjectSection).where(
        ProjectSection.project_id == project_id,
        ProjectSection.section_type == section_type,
    )

    return db.scalar(statement)

def get_all_sections(
    db: Session,
    project_id: UUID,
) -> list[ProjectSection]:
    statement = select(ProjectSection).where(
        ProjectSection.project_id == project_id
    )

    sections = db.scalars(statement).all()
    section_order = {
        section_type: index
        for index, section_type in enumerate(SECTION_SCHEMAS)
    }

    return sorted(
        sections,
        key=lambda section: section_order[section.section_type],
    )

def update_section(
    db: Session,
    project_id: UUID,
    section_type: str,
    changes: dict[str, Any],
) -> ProjectSection | None:
    # 1. Recuperar la sección.
    section = get_section(db, project_id, section_type)

    if section is None:
        return None

    schema = SECTION_SCHEMAS[section_type]

    # 2. Validar los cambios recibidos.
    validated_changes = schema.model_validate(changes)

    # 3. Recuperar y combinar el contenido actual con los cambios.
    current_content = schema.model_validate(section.content).model_dump()

    changes_content = validated_changes.model_dump(
        include=validated_changes.model_fields_set,
        mode="json",
    )

    merged_content = current_content | changes_content

    # 4. Validar el contenido completo.
    validated_content = schema.model_validate(merged_content)

    # 5. Guardar el contenido actualizado.
    section.content = validated_content.model_dump(mode="json")

    # Actualizar el estado si la sección todavía no se había iniciado.
    if section.status == "not_started":
        section.status = "in_progress"

    return section
