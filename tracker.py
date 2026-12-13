"""A small command-line time tracker."""

import argparse
import csv
import json
from collections.abc import Iterable, Mapping
from datetime import datetime, timezone
from pathlib import Path


STATE_FILE = Path(__file__).with_name("state.json")
LOG_FILE = Path(__file__).with_name("log.csv")
LOG_FIELDS = ("date", "task", "start", "end", "minutes")


def calculate_minutes(started_at: datetime, ended_at: datetime) -> int:
    """Return the non-negative whole minutes between two timestamps."""
    return max(0, int((ended_at - started_at).total_seconds() // 60))


def sum_minutes_by_task(
    entries: Iterable[Mapping[str, str]], report_date: str
) -> dict[str, int]:
    """Sum logged minutes by task for one ISO-formatted date."""
    totals: dict[str, int] = {}
    for entry in entries:
        if entry["date"] == report_date:
            task = entry["task"]
            totals[task] = totals.get(task, 0) + int(entry["minutes"])
    return totals


def start_task(task_name: str) -> None:
    if STATE_FILE.exists():
        state = json.loads(STATE_FILE.read_text(encoding="utf-8"))
        running_task = state.get("task", "неизвестная задача")
        raise SystemExit(
            f"Ошибка: уже выполняется задача «{running_task}». "
            "Сначала остановите её командой stop."
        )

    state = {
        "task": task_name,
        "started_at": datetime.now(timezone.utc).isoformat(),
    }
    STATE_FILE.write_text(
        json.dumps(state, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    print(f"Started: {task_name}")


def stop_task() -> None:
    if not STATE_FILE.exists():
        raise SystemExit(
            "Ошибка: сейчас нет активной задачи. "
            "Чтобы начать отсчёт, используйте start \"название задачи\"."
        )

    state = json.loads(STATE_FILE.read_text(encoding="utf-8"))
    started_at = datetime.fromisoformat(state["started_at"])
    ended_at = datetime.now(timezone.utc)
    minutes = calculate_minutes(started_at, ended_at)

    needs_header = not LOG_FILE.exists() or LOG_FILE.stat().st_size == 0
    with LOG_FILE.open("a", encoding="utf-8", newline="") as log_file:
        writer = csv.DictWriter(log_file, fieldnames=LOG_FIELDS)
        if needs_header:
            writer.writeheader()
        writer.writerow(
            {
                "date": started_at.astimezone().date().isoformat(),
                "task": state["task"],
                "start": started_at.isoformat(),
                "end": ended_at.isoformat(),
                "minutes": minutes,
            }
        )

    STATE_FILE.unlink()
    print(f"Stopped: {state['task']} ({minutes} min)")


def report_today() -> None:
    today = datetime.now().astimezone().date().isoformat()
    if LOG_FILE.exists():
        with LOG_FILE.open("r", encoding="utf-8", newline="") as log_file:
            totals = sum_minutes_by_task(csv.DictReader(log_file), today)
    else:
        totals = {}

    if not totals:
        print(f"No completed tasks for {today}.")
        return

    print(f"Report for {today}:")
    for task, minutes in totals.items():
        print(f"{task}: {minutes} min")


def main() -> None:
    parser = argparse.ArgumentParser(description="Track time spent on tasks.")
    subparsers = parser.add_subparsers(dest="command", required=True)
    start_parser = subparsers.add_parser("start", help="Start timing a task")
    start_parser.add_argument("task", help="Task name")
    subparsers.add_parser("stop", help="Stop timing the current task")
    subparsers.add_parser("report", help="Show today's time totals by task")
    args = parser.parse_args()

    if args.command == "start":
        start_task(args.task)
    elif args.command == "stop":
        stop_task()
    elif args.command == "report":
        report_today()


if __name__ == "__main__":
    main()
