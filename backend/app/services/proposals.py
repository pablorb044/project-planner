from uuid import UUID

from sqlalchemy.orm import Session
from pydantic import ValidationError

from app.models import ChangeProposal
from app.proposal_schemas import ChangeProposalInput
from app.services.planning import SECTION_SCHEMAS, get_section

def create_change_proposal(
    db: Session,
    project_id: UUID,
    proposal_data: ChangeProposalInput,
) -> ChangeProposal | None:
    section = get_section(
        db,
        project_id,
        proposal_data.section,
    )

    if section is None:
        return None

    section_schema = SECTION_SCHEMAS[proposal_data.section]

    if proposal_data.field not in section_schema.model_fields:
        raise ValueError("The proposed field does not exist in this section.")
    try:
        validated_section = section_schema.model_validate({
            proposal_data.field: proposal_data.proposed_value,
        })
    except ValidationError as exc:
        raise ValueError(
            "The proposed value is invalid for this field."
        ) from exc

    proposed_value = validated_section.model_dump(
    mode="json",
    )[proposal_data.field]

    current_value = section.content.get(proposal_data.field)

    proposal = ChangeProposal(
        project_id=project_id,
        content={
            "section": proposal_data.section,
            "field": proposal_data.field,
            "current_value": current_value,
            "proposed_value": proposed_value,
            "reason": proposal_data.reason,
        },
    )

    db.add(proposal)

    return proposal
