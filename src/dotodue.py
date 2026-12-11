from dataclasses import dataclass
from datetime import datetime
from typing import Optional

@dataclass
class Task:
    title: str
    category: Optional[str] = None
    deadline: Optional[str] = None

tasks: list[Task] = []

def add_task(title) -> bool:
    if not isinstance(title, str) or not title.strip():
        print("Error: Judul / nama tugas tidak boleh kosong")
        return False

    task = Task(title=title.strip())
    tasks.append(task)
    index = len(tasks)
    print(f"Tugas [{index}] {task.title} telah dibuat")
    return True

def list_task() -> None:
        if not tasks:
            print("Belum ada tugas")
            return

        for index, task in enumerate(tasks, start=1):
            print(f"[{index}] {task.title}")

def main() -> None:

    while True:
        try:
            line = input("> ").strip()
        except (EOFError, KeyboardInterrupt):
            print()
            break

        if not line:
            continue

        command, _, argument = line.partition(" ")
        command = command.lower()

        if command == "add":
            add_task(argument)

        elif command == "list":
            list_task()

        else:
            print(f"Error: perintah `{command}' tidak dikenal")


if __name__ == "__main__":
    main()