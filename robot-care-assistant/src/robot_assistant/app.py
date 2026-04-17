from .services import CommandParser, RobotContext, TaskExecutor, status_report


def main() -> None:
    ctx = RobotContext()
    executor = TaskExecutor()

    print("Robot Care Assistant ready. Type commands, 'status', or 'quit'.")

    while True:
        raw = input("> ").strip()
        if raw.lower() in {"quit", "exit"}:
            print("Goodbye. Stay safe.")
            return
        if raw.lower() == "status":
            print(status_report(ctx))
            continue

        try:
            task = CommandParser.parse(raw)
            output = executor.execute(task)
            ctx.task_log.append(task)
            print(output)
        except ValueError as err:
            print(f"Error: {err}")


if __name__ == "__main__":
    main()
