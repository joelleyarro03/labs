from robot_assistant.models import TaskStatus, TaskType
from robot_assistant.services import CommandParser, RobotContext, TaskExecutor, status_report


def test_parse_clean_command() -> None:
    task = CommandParser.parse("clean bedroom")
    assert task.task_type == TaskType.CLEAN
    assert task.details["room"] == "bedroom"


def test_medicine_task_requires_review() -> None:
    executor = TaskExecutor()
    task = CommandParser.parse("medicine aspirin 08:00")
    message = executor.execute(task)

    assert "reminder" in message.lower()
    assert task.status == TaskStatus.NEEDS_HUMAN_REVIEW


def test_status_report_has_recent_tasks() -> None:
    ctx = RobotContext()
    executor = TaskExecutor()

    task = CommandParser.parse("sweep hallway")
    executor.execute(task)
    ctx.task_log.append(task)

    report = status_report(ctx)
    assert "Task summary" in report
    assert "sweep" in report
