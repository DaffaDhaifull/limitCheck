"""
Module hitung.py
Berisi fungsi-fungsi logika matematika dasar untuk menganalisis
kekontinuan fungsi potongan (piecewise function) di titik sambung x = a.
"""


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


def cek_kekontinuan(limit_kiri, limit_kanan, nilai_fa):
    """
    Memeriksa apakah fungsi kontinu di titik x = a berdasarkan tiga syarat:
    1. Nilai f(a) terdefinisi (selalu ada pada fungsi potongan ini).
    2. Limit kiri sama dengan limit kanan (limit ada).
    3. Nilai limit sama dengan f(a).

    Mengembalikan tuple (status: bool, alasan: str).
    """
    # Toleransi kecil digunakan untuk menghindari error presisi koma desimal (floating-point)
    toleransi = 0.000001

    # Membandingkan selisih limit kiri dengan limit kanan, serta limit kanan dengan f(a)
    syarat_limit_sama = abs(limit_kiri - limit_kanan) < toleransi
    syarat_sama_dengan_fa = abs(limit_kanan - nilai_fa) < toleransi

    # Pembulatan sederhana agar tampilan angka di kalimat alasan lebih rapi
    teks_kiri = str(round(limit_kiri, 6))
    teks_kanan = str(round(limit_kanan, 6))
    teks_fa = str(round(nilai_fa, 6))

    if syarat_limit_sama and syarat_sama_dengan_fa:
        status = True
        alasan = (
            "Fungsi KONTINU di titik x = a karena nilai Limit Kiri ("
            + teks_kiri
            + ") sama dengan Limit Kanan ("
            + teks_kanan
            + "), dan keduanya sama dengan nilai fungsi f(a) ("
            + teks_fa
            + ")."
        )
    else:
        status = False
        if not syarat_limit_sama:
            alasan = (
                "Fungsi TIDAK KONTINU di titik x = a karena nilai Limit Kiri ("
                + teks_kiri
                + ") tidak sama dengan Limit Kanan ("
                + teks_kanan
                + "), sementara nilai f(a) adalah "
                + teks_fa
                + ". Terjadi loncatan pada kurva."
            )
        else:
            alasan = (
                "Fungsi TIDAK KONTINU di titik x = a karena meskipun Limit Kiri ("
                + teks_kiri
                + ") sama dengan Limit Kanan ("
                + teks_kanan
                + "), nilainya tidak sama dengan f(a) ("
                + teks_fa
                + ")."
            )

    return status, alasan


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
