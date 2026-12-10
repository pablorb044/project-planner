from dataclasses import dataclass
from uuid import UUID

from sqlalchemy.orm import Session


@dataclass
class PlannerDependencies:
    db: Session
    project_id: UUID