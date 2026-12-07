# Pengaduan Hak Pekerja

Aplikasi terminal (Python) untuk mencatat pengaduan pelanggaran hak pekerja.
PAS Project Based · Pemrograman Terstruktur · Kelas X RPL

## Identitas

| | |
|---|---|
| Nama | _alfie fauzan_ |
| Kelas | _X RPL_ |
| Repo | _https://github.com/egancreated/pengaduan-hak-pekerja.git_ |

## 01. Masalah dan poin SDG

| SDG | Target (terjemahan bebas dari [UN SDGs](https://sdgs.un.org/goals)) | Bagian aplikasi |
|---|---|---|
| 8 – Pekerjaan Layak dan Pertumbuhan Ekonomi | **8.7** menghapus pekerja anak; **8.8** melindungi hak pekerja dan lingkungan kerja yang aman | Jenis pelanggaran: upah, lembur, K3, PHK sepihak, pekerja anak + rekap per jenis |
| 16 – Perdamaian, Keadilan, dan Kelembagaan yang Tangguh | **16.3** akses keadilan yang setara bagi semua; **16.6** lembaga yang akuntabel dan transparan | Lapor boleh anonim + status Antri → Proses → Selesai yang bisa dipantau |

Data masalah nyata:

- Kanal **Lapor Menaker** milik Kemnaker dibuka 12 November 2025. Dalam 8 hari pertama ada **884 aduan**, dengan 427 di antaranya soal upah dan 441 soal hubungan kerja (satu aduan bisa lebih dari satu jenis). ([detikNews, 20 Nov 2025](https://news.detik.com/berita/d-8220766/layanan-lapor-menaker-terima-884-aduan-ini-jenis-pelanggarannya))
- Menurut BPS, **2,85% anak usia 10–17 tahun** termasuk pekerja anak pada 2024, naik dari 2,39% pada 2023 dan tertinggi dalam tujuh tahun. ([CNBC Indonesia, Jan 2026](https://www.cnbcindonesia.com/research/20260131130333-128-706952/pekerja-anak-ri-meledak-tertinggi-7-tahun-laki-laki-paling-terdampak))

Pekerja sering takut melapor karena khawatir dipecat atau dimusuhi atasan, jadi aplikasi ini membolehkan pelapor tanpa nama.

## 02. Fitur

| Menu | Fungsi |
|---|---|
| 1. Buat pengaduan baru | **Create** – pelapor (kosong = Anonim), tempat kerja, jenis pelanggaran, kronologi; status otomatis `Antri` |
| 2. Lihat semua pengaduan | **Read** – tabel pengaduan beserta kronologi dan tindak lanjut |
| 3. Ubah status / tindak lanjut | **Update** – Antri → Proses → Selesai + catatan tindak lanjut |
| 4. Hapus pengaduan | **Delete** – hanya yang berstatus `Selesai`, dengan konfirmasi y/n |
| 5. Rekap status dan jenis | Jumlah per status dan per jenis pelanggaran (loop + dictionary) |

## 03. Cara menjalankan

Butuh Python 3 (tanpa library tambahan).

```
cd sdg8_16_pengaduan_pekerja
python main.py
```

Uji logika otomatis: `python logika.py` → harus tampil `Semua uji logika lulus.`

## 04. Alur data

```
 Pengguna (pekerja / petugas)
    │ ketik input
    ▼
 main.py ── menu, input, validasi, tampilan tabel
    │ panggil fungsi
    ▼
 logika.py ── tambah / ubah / hapus / rekap (mengubah list, return hasil)
    │ list of dictionary
    ▼
 db_manager.py ── muat_data() saat mulai, simpan_data() setiap ada perubahan
    │
    ▼
 data.json
```

Contoh satu data pengaduan:

```json
{"pelapor": "Anonim", "tempat_kerja": "Toko Sinar Jaya", "jenis": "Upah di bawah UMP", "kronologi": "Kerja 6 hari seminggu, digaji 1,2 juta per bulan", "status": "Selesai", "tindak_lanjut": "Mediasi, upah disesuaikan mulai bulan depan", "waktu_lapor": "2026-12-01 09:15"}
```

## 05. Tiga keputusan desain

1. **Nama pelapor boleh kosong (otomatis "Anonim").** Pekerja yang melapor bisa takut dipecat.
2. **Satu fungsi `rekap(data, kunci, daftar_nilai)` untuk dua rekap.** Rekap status (SDG 16) dan rekap jenis pelanggaran (SDG 8) memakai fungsi yang sama, cukup ganti kuncinya.
3. **Pengaduan hanya bisa dihapus kalau statusnya Selesai, dan JSON rusak tidak ditimpa** (dipindah ke `data_rusak.json`). Pengaduan yang belum ditangani tidak boleh hilang.

## 06. Tabel uji

Semua skenario sudah dijalankan dan hasilnya sesuai.

| No | Skenario | Input | Hasil yang diharapkan | Hasil |
|---|---|---|---|---|
| 1 | Pelapor dikosongkan | nama pelapor Enter | Tersimpan sebagai `Anonim` | ✅ |
| 2 | Teks wajib kosong | tempat kerja dikosongkan | Pesan "Tidak boleh kosong", diminta ulang | ✅ |
| 3 | Huruf di input angka | jenis `abc` | Pesan "Harus angka", diminta ulang | ✅ |
| 4 | Angka nol | jenis `0` | Pesan "harus lebih dari 0", diminta ulang | ✅ |
| 5 | Pilihan tidak ada | jenis `9` | Pesan "Pilihan tidak ada", diminta ulang | ✅ |
| 6 | Menu tidak ada | `7` | Pesan "Menu tidak ada" | ✅ |
| 7 | Nomor pengaduan salah | ubah nomor `50` | Pesan "Nomor 50 tidak ada", kembali ke menu | ✅ |
| 8 | Hapus yang belum selesai | hapus pengaduan `Antri` | Ditolak: "Hanya laporan berstatus Selesai..." | ✅ |
| 9 | Ubah lalu hapus | ubah ke `Selesai`, lalu hapus | Pengaduan terhapus | ✅ |
| 10 | Batal hapus | jawab `n` | "Batal menghapus", data tetap | ✅ |
| 11 | Data awet | ubah data, keluar, buka lagi | Data sama seperti sebelum keluar | ✅ |
| 12 | `data.json` dihapus | hapus file lalu jalankan | Pesan info, mulai kosong, tidak crash | ✅ |
| 13 | `data.json` rusak | isi file `{rusak` | File lama jadi `data_rusak.json`, mulai kosong | ✅ |
| 14 | Rekap | menu 5 | Jumlah per status, per jenis, dan total benar | ✅ |

## Batasan

- Aplikasi ini hanya mencatat. Pengaduan sungguhan tetap disampaikan ke Disnaker atau kanal Lapor Menaker.
- Semua orang yang membuka program bisa melihat semua pengaduan, dan `data.json` tidak dienkripsi.
- Data contoh di `data.json` fiktif.

## 07. Link video presentasi

_(isi link Google Drive / YouTube)_

## Catatan bantuan AI

_(Wajib diisi dengan jujur sesuai aturan PAS.)_ Contoh: "Kerangka kode dan README awal dibuat dengan bantuan AI (Claude). Saya membaca, menjalankan, menguji, dan mengubah bagian ... sendiri."
