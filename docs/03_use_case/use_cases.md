# Use Cases: Do-To-Due

![Use case diagram](use_case_diagram.png)

## UC1: Tambah Tugas
- **Actor:** Pengguna
- **Requirement:** R1,R3,R4
- **Main steps:**
1. Pengguna menambahkan judul tugas dengan `add <task name>`
2. Aplikasi menampilkan input untuk menambahkan tenggat dan label pada tugas
3. Pengguna menambahkan tenggat dan label pada tugas (opsional)
4. Aplikasi menyimpan tugas baru
5. Aplikasi menampilkan pesan "Tugas `<indeks>` `<nama tugas>` (kategori: `<nama label>`) telah dibuat dengan tenggat `<batas waktu>`"
- **Tidak mengisi input opsional:**
  - Tenggat kosong: Aplikasi menampilkan pesan "Tugas `<indeks>` `<nama tugas>` (kategori: `<nama label>`) telah dibuat"
  - Label kosong: Aplikasi menampilkan pesan "Tugas `<indeks>` `<nama tugas>` telah dibuat dengan tenggat `<batas waktu>`"
  - Tenggat dan label kosong: Aplikasi menampilkan pesan "Tugas `<indeks>` `<nama tugas>` telah dibuat"
- **Wrong Input:**
  - Judul (nama tugas) kosong: Aplikasi menampilkan pesan "Judul tidak boleh kosong"


## UC2: Lihat Daftar Tugas
- **Actor:** Pengguna
- **Requirement:** R2,R10,R11
- **Main steps:**
1. Pengguna melihat daftar tugas beserta kategorinya dengan `list`
- **Optional steps:**
- Pengguna melihat daftar tugas pada kategori tertentu dengan  `list <nama kategori>`
- Pengguna dapat melihat tugas dengan urutan tertentu: `list top` untuk mengurutkan tugas berdasarkan tenggat terdekat, `list last` untuk mengurutkan tugas berdasarkan tenggat terjauh
 **Wrong Input:**
  - Nama label (kategori) salah: Aplikasi menampilkan pesan "Kategori tidak ditemukan"




