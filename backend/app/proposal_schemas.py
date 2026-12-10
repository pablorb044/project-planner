
from typing import Any, Literal

from pydantic import BaseModel, ConfigDict, Field


ProposalSection = Literal[
    "definition",
    "feasibility",
    "technical_design",
    "scope",
    "roadmap",
]


class ChangeProposalInput(BaseModel):
    model_config = ConfigDict(extra="forbid")

    section: ProposalSection
    field: str = Field(min_length=1)
    proposed_value: Any
    reason: str = Field(min_length=1)
