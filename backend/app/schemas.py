
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field
from typing import Literal
from pydantic import BaseModel, ConfigDict, Field, field_validator

class ProjectCreateResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    project_id: UUID
    access_key: str


class ProjectAccessRequest(BaseModel):
    access_key: str = Field(
        min_length=43,
        max_length=43,
        pattern=r"^[A-Za-z0-9_-]{43}$",
    )


class ProjectAccessResponse(BaseModel):
    project_id: UUID


class ConversationRequest(BaseModel):
    section_type: Literal[
        "definition",
        "feasibility",
        "technical_design",
        "scope",
        "roadmap",
    ]
    content: str = Field(min_length=1)

    @field_validator("content")
    @classmethod
    def validate_content(cls, value: str) -> str:
        if not value.strip():
            raise ValueError("Message content cannot be empty.")
        return value


class ConversationResponse(BaseModel):
    response: str
