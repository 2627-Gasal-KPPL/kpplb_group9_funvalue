# Design: Do-To-Due
## Commands
| Command  | What it does | Example
|----------|----------|----------|
| `add <task name>`  | Menambah tugas baru, lalu menanyakan tenggat dan label | `add Baca Buku`,  |
| `y` / `n` | Menjawab apakah ingin menambah tenggat / label | `y` |
| `DD-MM-YYYY HH:MM` | Menambah tenggat tugas (jika tenggat sudah lewat, diminta konfirmasi y/n) |   `01-01-2027 23:59` |
| `<label tugas>`  | Menambah label tugas (disimpan di field `category`) | `Daily activity` |
| `list`  | Menampilkan daftar tugas  | `list` |

## Data Storage
Tugas disimpan dalam file `task.json` (list objek dengan field `title`, `category`, `deadline`). File dibaca saat aplikasi dimulai dan ditulis ulang setiap tugas ditambahkan.


## Code Structure
| Functions  | Job | Req
|----------|----------|----------|
| `add_task`  | Menambah tugas baru | R1 |
| `ask_yes_no`  | Meminta input y/n sampai valid | R3, R4 |
| `ask_deadline`  | Meminta tenggat, validasi format dan konfirmasi jika sudah lewat | R3 |
| `ask_label`  | Meminta label tugas | R4 |
| `load_tasks`, `save_tasks`  | Membaca / menyimpan tugas ke `task.json` | R9 |
| `list`  | Menampilkan daftar tugas  | R2 |