# Use Cases: Do-To-Due

![Use case diagram](use_case_diagram.png)

## UC1: Tambah Tugas
- **Actor:** Pengguna
- **Requirement:** R1,R3,R4,R9
- **Main steps:**
1. Pengguna menambahkan judul tugas dengan `add <task name>`
2. Aplikasi menanyakan "Tambah tenggat? (y/n)"
3. Jika `y`, pengguna memasukkan tenggat dengan format `DD-MM-YYYY hh:mm`. Jika `n`, lanjut tanpa tenggat
4. Aplikasi menanyakan "Tambah label? (y/n)"
5. Jika `y`, pengguna memasukkan nama label (bebas, lalu Enter). Jika `n`, lanjut tanpa label
6. Aplikasi menyimpan tugas baru ke `tasks.json`
7. Aplikasi menampilkan pesan "Tugas [`<indeks>`] `<nama tugas>` telah dibuat"
- **Tidak mengisi input opsional:**
  - Tenggat `n`: tugas dibuat tanpa tenggat
  - Label `n` atau label dikosongkan (langsung Enter): tugas dibuat tanpa label
- **Wrong Input:**
  - Judul (nama tugas) kosong: Aplikasi menampilkan pesan "Error: Judul / nama tugas tidak boleh kosong"
  - Jawaban pertanyaan bukan `y` atau `n`: Aplikasi menampilkan pesan "Error: masukkan 'y' atau 'n'" dan mengulang pertanyaan
  - Format tenggat tidak valid (termasuk tanggal yang tidak ada, misal 31-02-2030): Aplikasi menampilkan pesan "Error: format tenggat tidak valid, gunakan DD-MM-YYYY hh:mm" dan mengulang input tenggat
  - Tenggat sudah lewat dari waktu sekarang: Aplikasi menampilkan "Tenggat sudah lewat dari waktu sekarang. Yakin? (y/n)". Jika `y`, tenggat diterima. Jika `n`, kembali ke input tenggat
  - Label bernama `done` (tanpa membedakan huruf besar/kecil): Aplikasi menampilkan pesan "Error: label tidak boleh bernama 'done'" dan mengulang input label
  - Input dibatalkan di tengah proses (Ctrl+C / Ctrl+D): Aplikasi menampilkan "Penambahan tugas dibatalkan" dan tugas tidak disimpan
  - Gagal menyimpan ke `tasks.json`: Aplikasi menampilkan pesan "Error: gagal menyimpan ke src/tasks.json" dan tugas tidak ditambahkan


## UC2: Lihat Daftar Tugas
- **Actor:** Pengguna
- **Requirement:** R2,R10,R11
- **Main steps:**
1. Pengguna melihat semua tugas dengan `list`
2. Aplikasi menampilkan setiap tugas dengan indeks, judul, tenggat, dan label (jika ada). Contoh: `[1] Baca Buku | Tenggat: 01-01-2030 10:00 (Sisa waktu: 100 hari 5 jam 2 menit) | Label: Daily`
- **Tampilan:**
  - Tugas yang belum selesai dan belum lewat tenggat ditampilkan dengan warna biasa beserta sisa waktu menuju tenggat (hari, jam, menit)
  - Tugas yang sudah lewat tenggat dan belum selesai ditampilkan berwarna merah
  - Tugas yang sudah selesai ditampilkan berwarna hijau (tanpa sisa waktu)
  - Indeks bersifat global: nomor tugas tidak berubah meskipun daftar difilter
- **Optional steps:**
  - Pengguna melihat tugas pada label tertentu dengan `list <nama label>` (tidak membedakan huruf besar/kecil)
  - Pengguna melihat semua tugas yang sudah selesai dengan `list done`
- **Wrong Input / kondisi khusus:**
  - Belum ada tugas: Aplikasi menampilkan pesan "Belum ada tugas"
  - Nama label tidak ditemukan: Aplikasi menampilkan pesan "Kategori tidak ditemukan"
  - `list done` saat belum ada tugas selesai: Aplikasi menampilkan pesan "Belum ada tugas yang selesai"
  - Tenggat pada `tasks.json` yang tidak valid ditampilkan apa adanya tanpa sisa waktu dan tanpa warna merah


## UC3: Edit Tugas
- **Actor:** Pengguna
- **Requirement:** R5
- **Main steps:**
1. Pengguna memilih tugas dengan `edit <indeks>`
2. Aplikasi menampilkan judul saat ini dan meminta judul baru. Enter berarti tidak diubah
3. Aplikasi menampilkan tenggat saat ini dan meminta tenggat baru (`DD-MM-YYYY hh:mm`). Enter berarti tidak diubah, `-` berarti tenggat dihapus
4. Aplikasi menampilkan label saat ini dan meminta label baru. Enter berarti tidak diubah, `-` berarti label dihapus
5. Aplikasi menyimpan perubahan ke `tasks.json`
6. Aplikasi menampilkan pesan "Tugas [`<indeks>`] `<nama tugas>` telah diubah"
- **Wrong Input:**
  - Indeks kosong: Aplikasi menampilkan pesan "Error: indeks tugas tidak boleh kosong"
  - Indeks bukan angka: Aplikasi menampilkan pesan "Error: indeks harus berupa angka"
  - Indeks di luar daftar: Aplikasi menampilkan pesan "Error: indeks tugas tidak ditemukan"
  - Format tenggat tidak valid atau tenggat sudah lewat: sama seperti UC1 (input diulang / diminta konfirmasi)
  - Label baru bernama `done`: Aplikasi menampilkan pesan "Error: label tidak boleh bernama 'done'" dan mengulang input label
  - Input dibatalkan di tengah proses (Ctrl+C / Ctrl+D): Aplikasi menampilkan "Pengeditan tugas dibatalkan" dan tugas tidak berubah
  - Gagal menyimpan: Aplikasi menampilkan pesan error dan tugas kembali ke kondisi sebelumnya
- **Catatan:** status selesai tugas tidak berubah saat diedit


## UC4: Hapus Tugas
- **Actor:** Pengguna
- **Requirement:** R8
- **Main steps:**
1. Pengguna menghapus tugas dengan `delete <indeks>`
2. Aplikasi menghapus tugas dan memperbarui `tasks.json`
3. Aplikasi menampilkan pesan "Tugas [`<indeks>`] `<nama tugas>` telah dihapus"
- **Wrong Input:**
  - Indeks kosong, bukan angka, atau di luar daftar: pesan error sama seperti UC3
  - Gagal menyimpan: Aplikasi menampilkan pesan error dan tugas tidak jadi dihapus
- **Catatan:** tugas langsung dihapus tanpa konfirmasi, dan indeks tugas setelahnya bergeser


## UC5: Tandai Tugas Selesai
- **Actor:** Pengguna
- **Requirement:** R6
- **Main steps:**
1. Pengguna menandai tugas selesai dengan `done <indeks>`
2. Aplikasi menyimpan status selesai ke `tasks.json`
3. Aplikasi menampilkan pesan "Tugas [`<indeks>`] `<nama tugas>` ditandai selesai"
4. Pada `list`, tugas tersebut ditampilkan berwarna hijau
- **Wrong Input:**
  - Indeks kosong, bukan angka, atau di luar daftar: pesan error sama seperti UC3
  - Tugas sudah selesai: Aplikasi menampilkan pesan "Error: tugas [`<indeks>`] `<nama tugas>` sudah selesai"


## UC6: Kembalikan Tugas ke Belum Selesai
- **Actor:** Pengguna
- **Requirement:** R7
- **Main steps:**
1. Pengguna mengembalikan status tugas dengan `undone <indeks>`
2. Aplikasi menyimpan status belum selesai ke `tasks.json`
3. Aplikasi menampilkan pesan "Tugas [`<indeks>`] `<nama tugas>` ditandai belum selesai"
- **Wrong Input:**
  - Indeks kosong, bukan angka, atau di luar daftar: pesan error sama seperti UC3
  - Tugas memang belum selesai: Aplikasi menampilkan pesan "Error: tugas [`<indeks>`] `<nama tugas>` belum selesai"


## UC7: Lihat Bantuan
- **Actor:** Pengguna
- **Requirement:** R12
- **Main steps:**
1. Pengguna mengetik `help`
2. Aplikasi menampilkan daftar semua perintah beserta sintaksnya (`add`, `list`, `list <label>`, `list done`, `edit`, `delete`, `done`, `undone`, `help`) dan format tenggat `DD-MM-YYYY hh:mm`
- **Wrong Input:**
  - Tidak ada. Teks tambahan setelah `help` diabaikan


## Penanganan Umum
- Perintah tidak dikenal: Aplikasi menampilkan pesan `Error: perintah <perintah> tidak dikenal`
- `tasks.json` rusak atau tidak bisa dibaca saat aplikasi dimulai: Aplikasi menampilkan pesan error dan memulai dengan daftar kosong
- Data tugas dibaca dari `tasks.json` saat aplikasi dimulai, sehingga tugas tetap ada setelah aplikasi dijalankan ulang
