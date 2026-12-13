import json
from dataclasses import dataclass, asdict
from datetime import datetime
from typing import Optional

DATA_FILE = "tasks.json"
DEADLINE_FORMAT = "%d-%m-%Y %H:%M"
RED = "\033[31m"
GREEN = "\033[32m"
RESET = "\033[0m"
RESERVED_LABEL = "done"

@dataclass
class Task:
    title: str
    category: Optional[str] = None
    deadline: Optional[str] = None
    done: bool = False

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

def read_deadline(raw: Optional[str] = None) -> str:
    while True:
        if raw is None:
            raw = input("Tenggat (DD-MM-YYYY hh:mm): ").strip()
        try:
            deadline = datetime.strptime(raw, DEADLINE_FORMAT)
        except ValueError:
            print("Error: format tenggat tidak valid, gunakan DD-MM-YYYY hh:mm")
            raw = None
            continue

        if deadline < datetime.now() and not ask_yes_no(
            "Tenggat sudah lewat dari waktu sekarang. Yakin? (y/n): "
        ):
            raw = None
            continue

        return deadline.strftime(DEADLINE_FORMAT)

def ask_deadline() -> Optional[str]:
    if not ask_yes_no("Tambah tenggat? (y/n): "):
        return None
    return read_deadline()

def is_valid_label(label: str) -> bool:
    if label.lower() == RESERVED_LABEL:
        print(f"Error: label tidak boleh bernama '{RESERVED_LABEL}'")
        return False
    return True

def ask_label() -> Optional[str]:
    if not ask_yes_no("Tambah label? (y/n): "):
        return None
    while True:
        label = input("Label: ").strip()
        if is_valid_label(label):
            return label or None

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

def time_left(task: Task) -> Optional[str]:
    if not task.deadline:
        return None
    try:
        delta = datetime.strptime(task.deadline, DEADLINE_FORMAT) - datetime.now()
    except ValueError:
        return None
    if delta.total_seconds() < 0:
        return None
    minutes = int(delta.total_seconds() // 60)
    days, minutes = divmod(minutes, 1440)
    hours, minutes = divmod(minutes, 60)
    return f"Sisa waktu: {days} hari {hours} jam {minutes} menit"

def list_task(label: str = "") -> None:
    if not tasks:
        print("Belum ada tugas")
        return

    label = label.strip().lower()
    only_done = label == RESERVED_LABEL
    if only_done:
        if not any(t.done for t in tasks):
            print("Belum ada tugas yang selesai")
            return
    elif label and not any((t.category or "").lower() == label for t in tasks):
        print("Kategori tidak ditemukan")
        return

    for index, task in enumerate(tasks, start=1):
        if only_done:
            if not task.done:
                continue
        elif label and (task.category or "").lower() != label:
            continue
        line = f"[{index}] {task.title}"
        if task.deadline:
            line += f" | Tenggat: {task.deadline}"
            remaining = None if task.done else time_left(task)
            if remaining:
                line += f" ({remaining})"
        if task.category:
            line += f" | Label: {task.category}"
        if task.done:
            line = f"{GREEN}{line}{RESET}"
        elif is_overdue(task):
            line = f"{RED}{line}{RESET}"
        print(line)

def parse_index(argument: str) -> Optional[int]:
    if not argument.strip():
        print("Error: indeks tugas tidak boleh kosong")
        return None

    try:
        index = int(argument.strip())
    except ValueError:
        print("Error: indeks harus berupa angka")
        return None

    if index < 1 or index > len(tasks):
        print("Error: indeks tugas tidak ditemukan")
        return None
    return index

def delete_task(argument: str) -> bool:
    index = parse_index(argument)
    if index is None:
        return False

    task = tasks.pop(index - 1)
    if not save_tasks():
        tasks.insert(index - 1, task)
        return False
    print(f"Tugas [{index}] {task.title} telah dihapus")
    return True

def set_done(argument: str, done: bool) -> bool:
    index = parse_index(argument)
    if index is None:
        return False

    task = tasks[index - 1]
    if task.done == done:
        state = "sudah selesai" if done else "belum selesai"
        print(f"Error: tugas [{index}] {task.title} {state}")
        return False

    task.done = done
    if not save_tasks():
        task.done = not done
        return False
    state = "selesai" if done else "belum selesai"
    print(f"Tugas [{index}] {task.title} ditandai {state}")
    return True

def edit_task(argument: str) -> bool:
    index = parse_index(argument)
    if index is None:
        return False

    old = tasks[index - 1]
    new = Task(title=old.title, category=old.category, deadline=old.deadline, done=old.done)

    new.title = input(f"Judul [{old.title}] (Enter = tetap): ").strip() or old.title

    raw = input(f"Tenggat [{old.deadline or '-'}] (Enter = tetap, - = hapus): ").strip()
    if raw == "-":
        new.deadline = None
    elif raw:
        new.deadline = read_deadline(raw)

    raw = input(f"Label [{old.category or '-'}] (Enter = tetap, - = hapus): ").strip()
    while not is_valid_label(raw):
        raw = input(f"Label [{old.category or '-'}] (Enter = tetap, - = hapus): ").strip()
    if raw == "-":
        new.category = None
    elif raw:
        new.category = raw

    tasks[index - 1] = new
    if not save_tasks():
        tasks[index - 1] = old
        return False
    print(f"Tugas [{index}] {new.title} telah diubah")
    return True

def show_help() -> None:
    print("Daftar perintah:")
    print("  add <judul>          Menambah tugas baru (lalu ditanya tenggat dan label)")
    print("  list                 Menampilkan semua tugas")
    print("  list <label>         Menampilkan tugas dengan label tertentu")
    print("  list done            Menampilkan tugas yang sudah selesai")
    print("  edit <indeks>        Mengubah judul, tenggat, atau label tugas")
    print("  delete <indeks>      Menghapus tugas")
    print("  done <indeks>        Menandai tugas selesai")
    print("  undone <indeks>      Mengembalikan tugas menjadi belum selesai")
    print("  help                 Menampilkan daftar perintah")
    print("Format tenggat: DD-MM-YYYY hh:mm (contoh: 01-01-2027 23:59)")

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
            list_task(argument)

        elif command == "delete":
            delete_task(argument)

        elif command == "edit":
            try:
                edit_task(argument)
            except (EOFError, KeyboardInterrupt):
                print("\nPengeditan tugas dibatalkan")

        elif command == "help":
            show_help()

        elif command == "done":
            set_done(argument, True)

        elif command == "undone":
            set_done(argument, False)

        else:
            print(f"Error: perintah `{command}' tidak dikenal")


if __name__ == "__main__":
    main()
