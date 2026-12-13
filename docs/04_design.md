# Design: Do-To-Due
## Commands
| Command  | What it does | Example
|----------|----------|----------|
| `add <task name>`  | Menambah tugas baru, lalu menanyakan tenggat dan label | `add Baca Buku`,  |
| `y` / `n` | Menjawab apakah ingin menambah tenggat / label | `y` |
| `DD-MM-YYYY HH:MM` | Menambah tenggat tugas (jika tenggat sudah lewat, diminta konfirmasi y/n) |   `01-01-2027 23:59` |
| `<label tugas>`  | Menambah label tugas (disimpan di field `category`, tidak boleh bernama `done`) | `Daily activity` |
| `list`  | Menampilkan daftar tugas beserta tenggat, label, dan sisa waktu (merah jika lewat tenggat, hijau jika selesai)  | `list` |
| `list <label>`  | Menampilkan tugas dengan label tertentu (indeks tetap global) | `list Daily activity` |
| `list done`  | Menampilkan tugas yang sudah selesai | `list done` |
| `edit <indeks>`  | Mengubah judul, tenggat, dan label tugas (Enter = tetap, `-` = hapus tenggat / label) | `edit 1` |
| `delete <indeks>`  | Menghapus tugas | `delete 1` |
| `done <indeks>`  | Menandai tugas selesai | `done 1` |
| `undone <indeks>`  | Mengembalikan tugas menjadi belum selesai | `undone 1` |
| `help`  | Menampilkan daftar semua command | `help` |

## Data Storage
Tugas disimpan dalam file `tasks.json`
```
[
  {
    "title": "kppl kuis",
    "category": "kppl",
    "deadline": "24-12-2026 23:59",
    "done": true
  },
]
```


## Code Structure
| Functions  | Job | Req
|----------|----------|----------|
| `add_task`  | Menambah tugas baru | R1 |
| `ask_yes_no`  | Meminta input y/n sampai valid | R3, R4 |
| `read_deadline`  | Membaca tenggat, validasi format dan konfirmasi jika sudah lewat | R3 |
| `ask_deadline`  | Menanyakan y/n lalu meminta tenggat | R3 |
| `is_valid_label`  | Menolak label bernama `done` | R4 |
| `ask_label`  | Menanyakan y/n lalu meminta label tugas | R4 |
| `load_tasks`, `save_tasks`  | Membaca / menyimpan tugas ke `tasks.json` | R9 |
| `is_overdue`, `time_left`  | Menentukan tugas lewat tenggat / menghitung sisa waktu | R3, R11 |
| `list_task`  | Menampilkan daftar tugas (semua, per label, atau `done`) | R2, R4, R6, R10, R11 |
| `parse_index`  | Memvalidasi indeks tugas untuk `edit`, `delete`, `done`, `undone` | R5, R6, R7, R8 |
| `edit_task`  | Mengubah judul, tenggat, dan label tugas | R5 |
| `delete_task`  | Menghapus tugas | R8 |
| `set_done`  | Menandai tugas selesai / belum selesai | R6, R7 |
| `show_help`  | Menampilkan daftar command | R12 |