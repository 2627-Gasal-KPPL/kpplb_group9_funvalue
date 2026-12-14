# Do-To-Due
Aplikasi to-do list berbasis terminal dengan fitur tenggat waktu (beserta sisa waktu), label kategori, status selesai, dan penyimpanan otomatis ke JSON.

## Members
- Ary Gustaf Muzaky (NRP: 5025251030)
- Rafi Atha Maulana (NRP: 5025251142)

## How to Run
Membutuhkan Python 3.13 atau lebih baru.

```
cd src
python dotodue.py
```

Ketik `help` di dalam aplikasi untuk melihat semua perintah yang tersedia, dan tekan `Ctrl+C` untuk keluar. Data tugas tersimpan otomatis di `src/tasks.json`.

## Example
```
> add Baca Buku
Tambah tenggat? (y/n): y
Tenggat (DD-MM-YYYY hh:mm): 01-01-2027 23:59
Tambah label? (y/n): y
Label: Daily activity
Tugas [1] Baca Buku telah dibuat
> list
[1] Baca Buku | Tenggat: 01-01-2027 23:59 (Sisa waktu: 19 hari 1 jam 40 menit) | Label: Daily activity
> done 1
Tugas [1] Baca Buku ditandai selesai
> list done
[1] Baca Buku | Tenggat: 01-01-2027 23:59 | Label: Daily activity
> help
Daftar perintah:
  add <judul>          Menambah tugas baru (lalu ditanya tenggat dan label)
  list                 Menampilkan semua tugas
  list <label>         Menampilkan tugas dengan label tertentu
  list done            Menampilkan tugas yang sudah selesai
  edit <indeks>        Mengubah judul, tenggat, atau label tugas
  delete <indeks>      Menghapus tugas
  done <indeks>        Menandai tugas selesai
  undone <indeks>      Mengembalikan tugas menjadi belum selesai
  help                 Menampilkan daftar perintah
Format tenggat: DD-MM-YYYY hh:mm (contoh: 01-01-2027 23:59)
```
