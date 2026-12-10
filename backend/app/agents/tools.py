from typing import Any, Literal

from pydantic_ai import RunContext

from app.agents.dependencies import PlannerDependencies
from app.proposal_schemas import ChangeProposalInput, ProposalSection
from app.services.planning import get_all_sections, get_section
from app.services.proposals import (
    create_change_proposal as create_change_proposal_service,
)

SectionType = Literal[
    "definition",
    "feasibility",
    "technical_design",
    "scope",
    "roadmap",
]


def get_project_information(
    ctx: RunContext[PlannerDependencies],
    section_type: SectionType | None = None,
) -> dict:
    """Consulta la información estructurada del proyecto.

    Si se indica una sección, devuelve únicamente esa sección.
    Si no se indica, devuelve todas las secciones del proyecto.
    La consulta es exclusivamente de lectura.
    """
    db = ctx.deps.db
    project_id = ctx.deps.project_id

    with db.begin():
        if section_type is not None:
            section = get_section(db, project_id, section_type)

            if section is None:
                return {"error": "La sección solicitada no existe."}

            sections = [section]
        else:
            sections = get_all_sections(db, project_id)

        result = {
            "sections": [
                {
                    "section_type": section.section_type,
                    "status": section.status,
                    "content": section.content,
                }
                for section in sections
            ]
        }

    return result


def create_change_proposal(
    ctx: RunContext[PlannerDependencies],
    section: ProposalSection,
    field: str,
    proposed_value: Any,
    reason: str,
) -> dict[str, Any]:
    """Crea una propuesta de cambio para una sección del proyecto.

    La propuesta queda pendiente de aceptación.
    Nunca modifica directamente la planificación.
    """
    db = ctx.deps.db
    project_id = ctx.deps.project_id

    proposal_data = ChangeProposalInput(
        section=section,
        field=field,
        proposed_value=proposed_value,
        reason=reason,
    )

    with db.begin():
        proposal = create_change_proposal_service(
            db,
            project_id,
            proposal_data,
        )

        if proposal is None:
            return {"error": "La sección solicitada no existe."}

        db.flush()

        result = {
            "proposal_id": str(proposal.id),
            "status": proposal.status,
            "content": proposal.content,
        }

    return result


def register_planner_tools(agent):
    agent.tool(get_project_information)
    agent.tool(create_change_proposal)
    return agent