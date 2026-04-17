from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime
from typing import Callable, Dict, List

from .models import RobotTask, TaskStatus, TaskType


@dataclass(slots=True)
class RobotContext:
    name: str = "CareBot"
    task_log: List[RobotTask] = field(default_factory=list)


class TaskExecutor:
    """Routes high-level tasks to domain handlers."""

    def __init__(self) -> None:
        self._handlers: Dict[TaskType, Callable[[RobotTask], str]] = {
            TaskType.CLEAN: self._handle_clean,
            TaskType.SWEEP: self._handle_sweep,
            TaskType.MEDICINE: self._handle_medicine,
            TaskType.TALK: self._handle_talk,
        }

    def execute(self, task: RobotTask) -> str:
        task.status = TaskStatus.IN_PROGRESS
        handler = self._handlers[task.task_type]
        message = handler(task)
        if task.status == TaskStatus.IN_PROGRESS:
            task.status = TaskStatus.COMPLETED
        return message

    def _handle_clean(self, task: RobotTask) -> str:
        room = task.details.get("room", "the room")
        return f"Starting cleaning routine in {room}. Vacuuming and wiping surfaces now."

    def _handle_sweep(self, task: RobotTask) -> str:
        area = task.details.get("area", "the floor")
        return f"Sweeping {area} and checking for obstacles for safe movement."

    def _handle_medicine(self, task: RobotTask) -> str:
        med_name = task.details.get("name", "medicine")
        schedule = task.details.get("time", "the scheduled time")
        task.status = TaskStatus.NEEDS_HUMAN_REVIEW
        return (
            f"Medication reminder created for {med_name} at {schedule}. "
            "Please confirm with a caregiver or patient before administration."
        )

    def _handle_talk(self, task: RobotTask) -> str:
        mood = task.details.get("mood", "neutral")
        if any(word in mood.lower() for word in ["sad", "lonely", "down"]):
            return (
                "I'm here with you. Would you like calming music, a breathing exercise, "
                "or to call someone you trust?"
            )
        return "I am happy to chat. Tell me about your day, and I will listen."


class CommandParser:
    """Converts basic text commands into RobotTask objects."""

    @staticmethod
    def parse(raw: str) -> RobotTask:
        parts = raw.strip().split()
        if not parts:
            raise ValueError("Please enter a command.")

        verb = parts[0].lower()

        if verb == "clean":
            return RobotTask(task_type=TaskType.CLEAN, details={"room": " ".join(parts[1:]) or "home"})
        if verb == "sweep":
            return RobotTask(task_type=TaskType.SWEEP, details={"area": " ".join(parts[1:]) or "home"})
        if verb == "medicine":
            if len(parts) < 3:
                raise ValueError("Usage: medicine <name> <HH:MM>")
            return RobotTask(task_type=TaskType.MEDICINE, details={"name": parts[1], "time": parts[2]})
        if verb == "talk":
            return RobotTask(task_type=TaskType.TALK, details={"mood": " ".join(parts[1:]) or "okay"})

        raise ValueError(f"Unknown command: {verb}")


def status_report(ctx: RobotContext) -> str:
    now = datetime.utcnow().strftime("%Y-%m-%d %H:%M UTC")
    if not ctx.task_log:
        return f"[{now}] No tasks yet."

    summary = [f"[{now}] Task summary:"]
    for task in ctx.task_log[-5:]:
        summary.append(f"- {task.task_type.value}: {task.status.value} ({task.id[:8]})")
    return "\n".join(summary)
