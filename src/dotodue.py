import json
from dataclasses import dataclass, asdict
from datetime import datetime
from typing import Optional

DATA_FILE = "src/task.json"
DEADLINE_FORMAT = "%d-%m-%Y %H:%M"
RED = "\033[31m"
RESET = "\033[0m"

@dataclass
class Task:
    title: str
    category: Optional[str] = None
    deadline: Optional[str] = None

tasks: list[Task] = []

def load_tasks() -> None:
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            for item in json.load(f):
                tasks.append(Task(**item))
    except FileNotFoundError:
        pass
    except (OSError, ValueError, TypeError):
        print(f"Error: {DATA_FILE} tidak bisa dibaca, memulai dengan daftar kosong")
        tasks.clear()

def save_tasks() -> bool:
    try:
        with open(DATA_FILE, "w", encoding="utf-8") as f:
            json.dump([asdict(task) for task in tasks], f, indent=2, ensure_ascii=False)
        return True
    except OSError:
        print(f"Error: gagal menyimpan ke {DATA_FILE}")
        return False

def ask_yes_no(prompt: str) -> bool:
    while True:
        answer = input(prompt).strip().lower()
        if answer in ("y", "n"):
            return answer == "y"
        print("Error: masukkan 'y' atau 'n'")

def ask_deadline() -> Optional[str]:
    if not ask_yes_no("Tambah tenggat? (y/n): "):
        return None

    while True:
        raw = input("Tenggat (DD-MM-YYYY hh:mm): ").strip()
        try:
            deadline = datetime.strptime(raw, DEADLINE_FORMAT)
        except ValueError:
            print("Error: format tenggat tidak valid, gunakan DD-MM-YYYY hh:mm")
            continue

        if deadline < datetime.now() and not ask_yes_no(
            "Tenggat sudah lewat dari waktu sekarang. Yakin? (y/n): "
        ):
            continue

        return deadline.strftime(DEADLINE_FORMAT)

def ask_label() -> Optional[str]:
    if not ask_yes_no("Tambah label? (y/n): "):
        return None
    return input("Label: ").strip() or None

def add_task(title) -> bool:
    if not isinstance(title, str) or not title.strip():
        print("Error: Judul / nama tugas tidak boleh kosong")
        return False

    task = Task(title=title.strip())
    task.deadline = ask_deadline()
    task.category = ask_label()

    tasks.append(task)
    if not save_tasks():
        tasks.pop()
        return False
    index = len(tasks)
    print(f"Tugas [{index}] {task.title} telah dibuat")
    return True

def is_overdue(task: Task) -> bool:
    if not task.deadline:
        return False
    try:
        return datetime.strptime(task.deadline, DEADLINE_FORMAT) < datetime.now()
    except ValueError:
        return False

def list_task() -> None:
        if not tasks:
            print("Belum ada tugas")
            return

        for index, task in enumerate(tasks, start=1):
            line = f"[{index}] {task.title}"
            if task.deadline:
                line += f" | Tenggat: {task.deadline}"
            if task.category:
                line += f" | Label: {task.category}"
            if is_overdue(task):
                line = f"{RED}{line}{RESET}"
            print(line)

def main() -> None:
    load_tasks()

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
            try:
                add_task(argument)
            except (EOFError, KeyboardInterrupt):
                print("\nPenambahan tugas dibatalkan")

        elif command == "list":
            list_task()

        else:
            print(f"Error: perintah `{command}' tidak dikenal")


if __name__ == "__main__":
    main()
