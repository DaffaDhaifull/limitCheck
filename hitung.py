"""
Module hitung.py
Berisi fungsi-fungsi logika matematika dasar untuk menganalisis
kekontinuan fungsi potongan (piecewise function) di titik sambung x = a.
"""

import math


def hitung_fx(x, p, q, r, s, t, a):
    """
    Menghitung nilai f(x) berdasarkan aturan fungsi potongan:
    - Jika x < a, gunakan fungsi linear: p * x + q
    - Jika x >= a, gunakan fungsi kuadrat: r * (x ** 2) + s * x + t
    """
    if x < a:
        # Bagian kiri untuk x lebih kecil dari a
        hasil = float(p * x + q)
    else:
        # Bagian kanan untuk x lebih besar atau sama dengan a
        hasil = float(r * (x ** 2) + s * x + t)

    return hasil


def hitung_limit_dan_fa(p, q, r, s, t, a):
    """
    Menghitung nilai limit kiri, limit kanan, dan nilai fungsi f(a)
    pada titik sambung x = a.
    Mengembalikan tiga nilai bertipe float.
    """
    # Limit kiri didekati dari bagian kiri (x < a) menggunakan p * a + q
    limit_kiri = float(p * a + q)

    # Limit kanan didekati dari bagian kanan (x >= a) menggunakan r * a^2 + s * a + t
    limit_kanan = float(r * (a ** 2) + s * a + t)

    # Nilai fungsi tepat di titik x = a menggunakan fungsi hitung_fx
    nilai_fa = hitung_fx(a, p, q, r, s, t, a)

    return limit_kiri, limit_kanan, nilai_fa


def _adalah_bilangan_valid(nilai):
    """
    Memeriksa apakah suatu nilai terdefinisi (bukan None), bukan boolean,
    dan merupakan bilangan real yang valid (berhingga, bukan NaN atau tak hingga).
    """
    if nilai is None or isinstance(nilai, bool):
        return False
    try:
        return math.isfinite(nilai)
    except TypeError:
        return False


def cek_kekontinuan(limit_kiri, limit_kanan, nilai_fa, a=None):
    """
    Memeriksa apakah fungsi kontinu di titik x = a menggunakan metode 3 syarat
    secara berurutan (short-circuit evaluation):
    1. Nilai f(a) ada (terdefinisi dan merupakan bilangan real berhingga).
    2. Limit di x = a ada (Limit Kiri sama dengan Limit Kanan dalam toleransi).
    3. Nilai limit sama dengan nilai fungsi f(a).

    Mengembalikan tuple (status: bool, alasan: str).
    """
    # Toleransi kecil digunakan untuk menghindari error presisi koma desimal (floating-point)
    toleransi = 1e-6

    # Format titik sambung x = a sesuai nilai a yang dimasukkan pengguna (jika valid)
    teks_a = str(round(float(a), 6)) if _adalah_bilangan_valid(a) else "a"

    # --- SYARAT 1: Cek keberadaan f(a) ---
    if not _adalah_bilangan_valid(nilai_fa):
        return (
            False,
            f"Fungsi TIDAK KONTINU di titik x = {teks_a} karena Syarat 1 tidak terpenuhi: "
            "nilai fungsi f(a) tidak terdefinisi (tidak ada).",
        )

    nilai_fa_float = float(nilai_fa)
    teks_fa = str(round(nilai_fa_float, 6))

    # --- SYARAT 2: Cek keberadaan limit lim x->a f(x) ---
    if not _adalah_bilangan_valid(limit_kiri) or not _adalah_bilangan_valid(limit_kanan):
        return (
            False,
            f"Fungsi TIDAK KONTINU di titik x = {teks_a} karena Syarat 2 tidak terpenuhi: "
            "limit tidak ada sebab nilai Limit Kiri atau Limit Kanan tidak terdefinisi.",
        )

    limit_kiri_float = float(limit_kiri)
    limit_kanan_float = float(limit_kanan)
    teks_kiri = str(round(limit_kiri_float, 6))
    teks_kanan = str(round(limit_kanan_float, 6))

    if abs(limit_kiri_float - limit_kanan_float) >= toleransi:
        return (
            False,
            f"Fungsi TIDAK KONTINU di titik x = {teks_a} karena Syarat 2 tidak terpenuhi: "
            f"limit tidak ada sebab Limit Kiri ({teks_kiri}) tidak sama dengan Limit Kanan ({teks_kanan}).",
        )

    # Jika Limit Kiri == Limit Kanan, tetapkan nilai limit untuk pengecekan Syarat 3
    nilai_limit = limit_kiri_float
    teks_limit = str(round(nilai_limit, 6))

    # --- SYARAT 3: Cek kesamaan nilai limit dengan nilai fungsi f(a) ---
    if abs(nilai_limit - nilai_fa_float) >= toleransi:
        return (
            False,
            f"Fungsi TIDAK KONTINU di titik x = {teks_a} karena Syarat 3 tidak terpenuhi: "
            f"nilai limit ({teks_limit}) tidak sama dengan f(a) ({teks_fa}).",
        )

    # Semua 3 syarat kekontinuan terpenuhi
    return (
        True,
        f"Fungsi KONTINU di titik x = {teks_a} karena memenuhi ketiga syarat kekontinuan: "
        f"(1) f(a) = {teks_fa} ada, "
        f"(2) lim x->a f(x) = {teks_limit} ada (Limit Kiri = Limit Kanan), "
        f"dan (3) lim x->a f(x) = f(a).",
    )


def buat_tabel_pendekatan(p, q, r, s, t, a):
    """
    Membuat tabel pendekatan nilai x menuju titik a dari sisi kiri dan kanan.
    Mengembalikan List of Dictionary berisi:
    - "Nilai x"
    - "Arah Pendekatan"
    - "Nilai f(x)"
    """
    # Daftar titik x yang sangat dekat dengan titik a dari kiri dan kanan
    daftar_x = [
        a - 0.1,
        a - 0.01,
        a - 0.001,
        a + 0.001,
        a + 0.01,
        a + 0.1,
    ]

    # List kosong untuk menampung setiap baris dictionary
    tabel_hasil = []

    # Perulangan for untuk menghitung f(x) dan menentukan arah pendekatan setiap titik
    for x in daftar_x:
        nilai_fx = hitung_fx(x, p, q, r, s, t, a)

        if x < a:
            arah = "Dari Kiri (x < a)"
        else:
            arah = "Dari Kanan (x > a)"

        # Menyimpan data satu baris dalam bentuk dictionary
        baris = {
            "Nilai x": round(float(x), 6),
            "Arah Pendekatan": arah,
            "Nilai f(x)": round(float(nilai_fx), 6),
        }
        tabel_hasil.append(baris)

    return tabel_hasil
