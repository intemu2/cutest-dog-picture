"""Menyalin gambar anjing terpilih ke /output/entry.png.

Gambar (dog.jpg) sudah dipilih lewat duel internal sebelum program ini
dibuat. Tugas program hanyalah memastikan berkasnya JPEG utuh yang
memenuhi batas lomba, lalu menulis bytenya apa adanya ke output.
Tanpa jaringan, tanpa jam, tanpa berkas di luar repo.

Deterministik: tidak ada re-encode, tidak ada angka acak, tidak ada
waktu — dua run pada berkas yang sama selalu menghasilkan byte yang sama.
"""

import hashlib
import os
import struct
import sys

MAKS_BYTE = 1048576
MAKS_SISI = 1024
KELUARAN = "/output/entry.png"


def baca_dimensi(data):
    """Kembalikan (lebar, tinggi) dari marker SOF pertama.

    Hanya berjalan di atas segmen header, marker demi marker.
    Data gambar setelah SOS tidak pernah dibaca.
    """
    i = 2
    n = len(data)
    while i < n:
        if data[i] != 0xFF:
            raise ValueError("marker tidak diawali FF")
        while i < n and data[i] == 0xFF:
            i += 1
        if i >= n:
            raise ValueError("berkas habis di tengah marker")
        awal = i - 1
        kode = data[i]
        i += 1
        if kode == 0xDA or kode == 0xD9:
            raise ValueError("SOS atau EOI sebelum SOF")
        if 0xC0 <= kode <= 0xCF and kode not in (0xC4, 0xC8, 0xCC):
            if awal + 9 > n:
                raise ValueError("segmen SOF terpotong")
            tinggi, lebar = struct.unpack_from(">HH", data, awal + 5)
            return lebar, tinggi
        if kode in (0x00, 0x01) or 0xD0 <= kode <= 0xD7:
            continue
        if awal + 4 > n:
            raise ValueError("panjang segmen terpotong")
        panjang = struct.unpack_from(">H", data, awal + 2)[0]
        if panjang < 2:
            raise ValueError("panjang segmen tidak sah")
        i = awal + 2 + panjang
        if i > n:
            raise ValueError("segmen melewati ujung berkas")
    raise ValueError("SOF tidak ditemukan")


def jalan():
    folder = os.path.dirname(os.path.abspath(__file__))
    try:
        with open(os.path.join(folder, "dog.jpg"), "rb") as f:
            isi = f.read()
    except OSError:
        print("dog.jpg tidak bisa dibaca", file=sys.stderr)
        return 1
    if not isi or len(isi) > MAKS_BYTE:
        print("ukuran berkas tidak memenuhi batas", file=sys.stderr)
        return 1
    if isi[:2] != b"\xff\xd8":
        print("bukan JPEG (magic FF D8 tidak cocok)", file=sys.stderr)
        return 1
    try:
        lebar, tinggi = baca_dimensi(isi)
    except ValueError as e:
        print("JPEG rusak: %s" % e, file=sys.stderr)
        return 1
    if lebar <= 0 or lebar > MAKS_SISI or tinggi <= 0 or tinggi > MAKS_SISI:
        print("dimensi di luar batas: %dx%d" % (lebar, tinggi), file=sys.stderr)
        return 1
    try:
        os.makedirs(os.path.dirname(KELUARAN), exist_ok=True)
        with open(KELUARAN, "wb") as keluar:
            keluar.write(isi)
    except OSError:
        print("gagal menulis output", file=sys.stderr)
        return 1
    sidik = hashlib.sha256(isi).hexdigest()
    print("sha256=%s size=%d dimensions=%dx%d" % (sidik, len(isi), lebar, tinggi))
    return 0


if __name__ == "__main__":
    sys.exit(jalan())
