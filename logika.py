from datetime import datetime

DAFTAR_STATUS = ["Antri", "Proses", "Selesai"]
DAFTAR_JENIS = [
    "Upah tidak dibayar",
    "Upah di bawah UMP",
    "Lembur tidak dibayar",
    "K3 / kecelakaan kerja",
    "PHK sepihak",
    "Pekerja anak",
]


def tambah_laporan(data, pelapor, tempat_kerja, jenis, kronologi):
    """Buat laporan baru berstatus Antri, masukkan ke list, lalu kembalikan laporan itu."""
    laporan = {
        "pelapor": pelapor or "Anonim",
        "tempat_kerja": tempat_kerja,
        "jenis": jenis,
        "kronologi": kronologi,
        "status": "Antri",
        "tindak_lanjut": "-",
        "waktu_lapor": datetime.now().strftime("%Y-%m-%d %H:%M"),
    }
    data.append(laporan)
    return laporan


def nomor_ke_indeks(data, nomor):
    """Nomor di layar mulai dari 1, indeks list mulai dari 0. None kalau nomor tidak ada."""
    if 1 <= nomor <= len(data):
        return nomor - 1
    return None


def ubah_laporan(data, indeks, status_baru, tindak_lanjut):
    """Ganti status laporan. Catatan tindak lanjut hanya diganti kalau diisi."""
    laporan = data[indeks]
    laporan["status"] = status_baru
    if tindak_lanjut:
        laporan["tindak_lanjut"] = tindak_lanjut
    return laporan


def hapus_laporan(data, indeks):
    """Hapus laporan dan kembalikan datanya. Hanya laporan Selesai yang boleh dihapus (None kalau ditolak)."""
    if data[indeks]["status"] != "Selesai":
        return None
    return data.pop(indeks)


def rekap(data, kunci, daftar_nilai):
    """Hitung jumlah laporan per nilai (per status atau per jenis) dengan loop dan dictionary."""
    hasil = {}
    for nilai in daftar_nilai:
        hasil[nilai] = 0
    for laporan in data:
        if laporan[kunci] in hasil:
            hasil[laporan[kunci]] += 1
    return hasil


# Uji mandiri: jalankan "python logika.py". Tidak ikut jalan saat dipanggil dari main.py.
if __name__ == "__main__":
    contoh = []
    tambah_laporan(contoh, "", "Toko A", "Upah di bawah UMP", "Digaji 1 juta per bulan")
    tambah_laporan(contoh, "Rudi", "Pabrik B", "Pekerja anak", "Ada pekerja umur 14 tahun")
    assert contoh[0]["pelapor"] == "Anonim"
    assert nomor_ke_indeks(contoh, 2) == 1
    assert nomor_ke_indeks(contoh, 3) is None
    assert hapus_laporan(contoh, 0) is None
    ubah_laporan(contoh, 0, "Selesai", "Dimediasi, upah disesuaikan")
    ubah_laporan(contoh, 1, "Proses", "")
    assert contoh[1]["tindak_lanjut"] == "-"
    assert rekap(contoh, "status", DAFTAR_STATUS) == {"Antri": 0, "Proses": 1, "Selesai": 1}
    assert rekap(contoh, "jenis", DAFTAR_JENIS)["Pekerja anak"] == 1
    assert hapus_laporan(contoh, 0)["tempat_kerja"] == "Toko A"
    print("Semua uji logika lulus.")
