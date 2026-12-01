from typing import Annotated, Literal

from pydantic import BaseModel, ConfigDict, Field, StringConstraints


NonEmptyString = Annotated[
    str,
    StringConstraints(strip_whitespace=True, min_length=1),
]


class PlanningBase(BaseModel):
    model_config = ConfigDict(extra="forbid")


# Project Definition

class ProjectDefinition(PlanningBase):
    name: NonEmptyString | None = None
    problem: str | None = None
    target_audience: str | None = None
    objectives: list[NonEmptyString] = Field(default_factory=list)
    general_features: list[NonEmptyString] = Field(default_factory=list)


# Feasibility

class Feasibility(PlanningBase):
    technical_feasibility: str | None = None
    available_resources: list[NonEmptyString] = Field(default_factory=list)
    budget: str | None = None
    time_constraints: str | None = None
    technical_risks: list[NonEmptyString] = Field(default_factory=list)
    limitations: list[NonEmptyString] = Field(default_factory=list)
    overall_assessment: str | None = None


# Technical Design

class TechnicalDesign(PlanningBase):
    frontend: str | None = None
    backend: str | None = None
    database: str | None = None
    architecture: str | None = None
    external_services: list[NonEmptyString] = Field(default_factory=list)
    technical_decisions: list[NonEmptyString] = Field(default_factory=list)
    technical_considerations: list[NonEmptyString] = Field(default_factory=list)


# Scope & MVP

class Scope(PlanningBase):
    mvp_description: str | None = None
    core_features: list[NonEmptyString] = Field(default_factory=list)
    out_of_scope: list[NonEmptyString] = Field(default_factory=list)


# Roadmap

TaskStatus = Literal["pending", "in_progress", "completed"]


class RoadmapTask(PlanningBase):
    name: NonEmptyString
    status: TaskStatus = "pending"


class RoadmapPhase(PlanningBase):
    name: NonEmptyString
    description: str | None = None
    tasks: list[RoadmapTask] = Field(default_factory=list)
    status: TaskStatus = "pending"


class RoadmapMilestone(PlanningBase):
    name: NonEmptyString
    description: str | None = None


class Roadmap(PlanningBase):
    phases: list[RoadmapPhase] = Field(default_factory=list)
    milestones: list[RoadmapMilestone] = Field(default_factory=list)
    timeline: str | None = None