# Testing: Do-To-Due

## Run 1 (Test add `add <task name>` and `list` )

| ID  | Req | Input | Expected | Actual | Result |
|-------|--------|--------------------------------|------------------------------|------------------------------|--------|
| T1 | R1 | add Baca Buku |  Tugas [1] Baca Buku telah dibuat | Tugas [1] Baca Buku telah dibuat    | pass |
| T2 | R2 | list | [1] Baca Buku  | [1] Baca Buku   | pass |

## Run 2 (Test tenggat, label, penyimpanan, dan penanganan input salah)

Pengujian dijalankan otomatis dengan memberikan input ke `src/dotodue.py` lewat stdin, setiap kasus di folder kosong yang baru (file data: `src/tasks.json`). Tanggal pengujian: 12-12-2026.

| ID  | Req | Input | Expected | Actual | Result |
|-----|-----|-------|----------|--------|--------|
| T1 | R1 | `add Baca Buku` → `n` → `n` | Tugas dibuat tanpa tenggat & label, tersimpan di JSON | `Tugas [1] Baca Buku telah dibuat`; JSON: `deadline: null`, `category: null` | pass |
| T2 | R1 | `add` (judul kosong) | Pesan error, tidak ada tugas | `Error: Judul / nama tugas tidak boleh kosong`; `list` → `Belum ada tugas` | pass |
| T3 | R3 | `add A` → `x` | Jawaban selain y/n ditolak dan pertanyaan diulang (tenggat & label) | `Error: masukkan 'y' atau 'n'` muncul 2x, lalu tugas dibuat | pass |
| T4 | R3 | `add A` → `y` → `abc` → `2030-01-01 10:00` | Format salah ditolak 2x, lalu input valid | `Error: format tenggat tidak valid, gunakan DD-MM-YYYY hh:mm` 2x; tersimpan `01-01-2030 10:00` | pass |
| T5 | R3 | `add A` → `y` → `31-02-2030 10:00` → `01-01-2030 10:00` | Tanggal yang tidak ada ditolak | Pesan format tidak valid, lalu input valid diterima | pass |
| T6 | R3 | `add A` → `y` → `01-01-2020 10:00` → `n` → `01-01-2030 10:00` | Tenggat lewat diberi konfirmasi; `n` kembali ke input tenggat | `Tenggat sudah lewat dari waktu sekarang. Yakin? (y/n)` → kembali meminta tenggat; tersimpan `01-01-2030 10:00` | pass |
| T7 | R3 | `add A` → `y` → `01-01-2020 10:00` → `y` | Konfirmasi `y` melanjutkan dengan tenggat lampau | Tugas dibuat dengan tenggat `01-01-2020 10:00` | pass |
| T8 | R4 | `add A` → `n` → `y` → `babayo` | Label tersimpan | JSON `category: "babayo"`; `list` → `[1] A \| Label: babayo` | pass |
| T9 | R4 | `add A` → `n` → `y` → (Enter kosong) | Tugas dibuat tanpa label | `category: null`; `list` → `[1] A` | pass |
| T10 | R2 | `list` dengan data: tenggat sejam yg lalu, tenggat 2027, tanpa tenggat | Hanya yang lewat tenggat berwarna merah | Baris `Lama` dibungkus kode ANSI merah (`ESC[31m ... ESC[0m`); dua baris lain tanpa warna | pass |
| T11 | R2 | `list` tanpa tugas | `Belum ada tugas` | `Belum ada tugas` | pass |
| T12 | - | `bru` | Pesan perintah tidak dikenal | ``Error: perintah `bru' tidak dikenal`` | pass |
| T13 | R3 | input berakhir (Ctrl+C) di tengah pengisian | Penambahan dibatalkan, tidak ada tugas tersimpan, program tidak crash | `Penambahan tugas dibatalkan`; `tasks.json` tidak dibuat | pass |

## Run 3 (Test `list <label>`, `list done`, `edit`, `delete`, sisa waktu, `done`, `undone`, `help`)

Pengujian dijalankan otomatis lewat stdin terhadap `src/dotodue.py` (file data: `src/tasks.json`). Tanggal pengujian: 13-12-2026.

| ID  | Req | Input | Expected | Actual | Result |
|-----|-----|-------|----------|--------|--------|
| T1 | R10, R11 | `list` dengan tugas belum lewat tenggat, lewat tenggat, dan tanpa tenggat | Sisa waktu tampil pada tugas belum lewat; lewat tenggat merah | `[1] A \| Tenggat: 15-12-2026 23:28 (Sisa waktu: 2 hari 3 jam 5 menit) \| Label: Daily`; baris `B` merah (`ESC[31m`) | pass |
| T2 | R2, R4 | `list Daily` (ada tugas berlabel `Daily` di indeks 1 dan `daily` di indeks 3) | Menampilkan tugas berlabel sama (case-insensitive) dengan indeks global | `[1] A ...` dan `[3] C \| Label: daily` | pass |
| T3 | R4 | `list TidakAda` | Pesan kategori tidak ditemukan | `Kategori tidak ditemukan` | pass |
| T4 | R5 | `edit 1` → judul `A Baru`, tenggat valid, label `Kerja` | Judul, tenggat, dan label berubah dan tersimpan di `tasks.json` | `Tugas [1] A Baru telah diubah`; `list` & JSON sesuai | pass |
| T5 | R5 | `edit 1` → judul Enter, tenggat `-`, label `-` | Judul tetap, tenggat dan label terhapus | `Tugas [1] A telah diubah`; JSON `deadline: null`, `category: null` | pass |
| T6 | R5 | `edit`, `edit x`, `edit 9` | Pesan error indeks kosong, bukan angka, dan tidak ditemukan | Ketiga pesan error muncul sesuai kasus | pass |
| T7 | R4, R5 | `edit 1` → label `Done`, lalu `Kerja` | Label `done` ditolak dan input diulang | `Error: label tidak boleh bernama 'done'`, lalu tersimpan `Kerja` | pass |
| T8 | R4 | `add Z` → `n` → `y` → `DONE`, lalu `Ok` | Label `done` ditolak saat `add` | `Error: label tidak boleh bernama 'done'`, lalu tersimpan `Ok` | pass |
| T9 | R8 | `delete 2`, lalu `list` | Tugas indeks 2 dihapus, indeks setelahnya bergeser, tersimpan di JSON | `Tugas [2] B telah dihapus`; tugas `C` menjadi `[2]` | pass |
| T10 | R8 | `delete`, `delete abc`, `delete 0` | Pesan error indeks tidak valid | Pesan error muncul sesuai kasus, data tidak berubah | pass |
| T11 | R6 | `done 1`, lalu `list done`| Tugas ditandai selesai, tampil hijau tanpa sisa waktu (mengalahkan merah) | Baris `[1]` dan `[2]` dibungkus kode ANSI hijau (`ESC[32m ... ESC[0m`) tanpa sisa waktu; JSON `done: true` | pass |
| T12 | R7 | `done 1` lalu `undone 1` | Status kembali belum selesai; `undone` kedua ditolak | `Tugas [1] A ditandai belum selesai`, lalu `Error: tugas [1] A belum selesai`; `list done` → `Belum ada tugas yang selesai` | pass |
| T13 | R6 | `list done` saat belum ada tugas selesai | Pesan belum ada tugas yang selesai | `Belum ada tugas yang selesai` | pass |
| T14 | R12 | `help` | Menampilkan semua daftar command dan format tenggat | Daftar perintah (`add`, `list`, `list <label>`, `list done`, `edit`, `delete`, `done`, `undone`, `help`) dan format tenggat tampil lengkap | pass |

## Summary

- Run 1 (2 kasus), Run 2 (13 kasus), dan Run 3 (15 kasus) seluruhnya **pass**.
- Semua requirement (R1–R12) sudah terverifikasi berjalan sesuai desain dan use case, termasuk penyimpanan `src/tasks.json` dan penanganan input salah.
- Catatan: warna merah/hijau pada `list` diverifikasi dari kode ANSI (`ESC[31m` / `ESC[32m`), dan aplikasi perlu dijalankan dari folder src (`python dotodue.py`) agar path ke `tasks.json` ditemukan.
