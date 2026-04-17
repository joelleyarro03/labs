from dataclasses import dataclass, field
from enum import Enum
from typing import Dict
import uuid


class TaskType(str, Enum):
    CLEAN = "clean"
    SWEEP = "sweep"
    MEDICINE = "medicine"
    TALK = "talk"


class TaskStatus(str, Enum):
    PENDING = "pending"
    IN_PROGRESS = "in_progress"
    COMPLETED = "completed"
    NEEDS_HUMAN_REVIEW = "needs_human_review"


@dataclass(slots=True)
class RobotTask:
    task_type: TaskType
    details: Dict[str, str]
    id: str = field(default_factory=lambda: str(uuid.uuid4()))
    status: TaskStatus = TaskStatus.PENDING
