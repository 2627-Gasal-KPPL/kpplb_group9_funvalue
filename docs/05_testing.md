# Testing: Do-To-Due

## Run 1 (Test add `add <task name>` and `list` )

| ID  | Req | Input | Expected | Actual | Result |
|-------|--------|--------------------------------|------------------------------|------------------------------|--------|
| T1 | R1 | add Baca Buku |  Tugas [1] Baca Buku telah dibuat | Tugas [1] Baca Buku telah dibuat    | pass |
| T2 | R2 | list | [1] Baca Buku  | [1] Baca Buku   | pass |

## Run 2 (Test tenggat, label, penyimpanan, dan penanganan input salah)

Pengujian dijalankan otomatis dengan memberikan input ke `src/dotodue.py` lewat stdin, setiap kasus di folder kosong yang baru (file data: `src/task.json`). Tanggal pengujian: 12-12-2026.

| ID  | Req | Input | Expected | Actual | Result |
|-----|-----|-------|----------|--------|--------|
| T1 | R1 | `add Baca Buku` → `n` → `n` | Tugas dibuat tanpa tenggat & label, tersimpan di JSON | `Tugas [1] Baca Buku telah dibuat`; JSON: `deadline: null`, `category: null` | pass |
| T2 | R1 | `add` (judul kosong) | Pesan error, tidak ada tugas | `Error: Judul / nama tugas tidak boleh kosong`; `list` → `Belum ada tugas` | pass |
| T3 | R3 | `add A` → `x` | Jawaban selain y/n ditolak dan pertanyaan diulang (tenggat & label) | `Error: masukkan 'y' atau 'n'` muncul 2x, lalu tugas dibuat | pass |
| T4 | R3 | `add A` → `y` → `abc` → `2030-01-01 10:00` | Format salah ditolak 2x, lalu input valid | `Error: format tenggat tidak valid, gunakan DD-MM-YYYY hh:mm` 2x; tersimpan `01-01-2030 10:00` | pass |
| T5 | R3 | `add A` → `y` → `31-02-2030 10:00` → `01-01-2030 10:00` | Tanggal yang tidak ada ditolak | Pesan format tidak valid, lalu input valid diterima | pass |
| T6 | R3 | `add A` → `y` → `01-01-2020 10:00` → `n` → `01-01-2030 10:00` | Tenggat lewat diberi konfirmasi; `n` kembali ke input tenggat | `Tenggat sudah lewat dari waktu sekarang. Yakin? (y/n)` → kembali meminta tenggat; tersimpan `01-01-2030 10:00` | pass |
| T7 | R3 | `add A` → `y` → `01-01-2020 10:00` → `y` | Konfirmasi `y` melanjutkan dengan tenggat lampau | Tugas dibuat dengan tenggat `01-01-2020 10:00` | pass |
| T8 | R4 | `add A` → `n` → `y` → `babayo` | Label tersimpan | JSON `category: "Daily activity"`; `list` → `[1] A \| Label: babayo` | pass |
| T9 | R4 | `add A` → `n` → `y` → (Enter kosong) | Tugas dibuat tanpa label | `category: null`; `list` → `[1] A` | pass |
| T10 | R2 | `list` dengan data: tenggat sejam yg lalu, tenggat 2027, tanpa tenggat | Hanya yang lewat tenggat berwarna merah | Baris `Lama` dibungkus kode ANSI merah (`ESC[31m ... ESC[0m`); dua baris lain tanpa warna | pass |
| T11 | R2 | `list` tanpa tugas | `Belum ada tugas` | `Belum ada tugas` | pass |
| T12 | - | `bru` | Pesan perintah tidak dikenal | ``Error: perintah `foo' tidak dikenal`` | pass |
| T13 | R3 | input berakhir (Ctrl+C) di tengah pengisian | Penambahan dibatalkan, tidak ada tugas tersimpan, program tidak crash | `Penambahan tugas dibatalkan`; `task.json` tidak dibuat | pass |

## Summary
