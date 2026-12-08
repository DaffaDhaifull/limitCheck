"""
hitung.py
---------
Modul logika matematika untuk memeriksa kekontinuan fungsi potongan
(piecewise function) di titik sambung x = a.

Model fungsi:
    f(x) = p*x + q         untuk x < a   (cabang kiri, linear)
    f(x) = r*x^2 + s*x + t untuk x >= a  (cabang kanan, kuadrat atau linear jika r=0)

Fungsi yang tersedia:
    - hitung_fx             : hitung nilai f(x) di satu titik
    - hitung_limit_dan_fa   : hitung limit kiri, limit kanan, dan f(a)
    - cek_kekontinuan       : periksa 3 syarat kekontinuan dan beri alasan
    - buat_tabel_pendekatan : buat tabel pendekatan x menuju a dari kiri dan kanan
"""

# ---------------------------------------------------------------------------
# KONSTANTA
# ---------------------------------------------------------------------------

TOLERANSI = 1e-6  # Batas toleransi selisih dua bilangan float agar dianggap sama


# ---------------------------------------------------------------------------
# FUNGSI UTAMA
# ---------------------------------------------------------------------------

def hitung_fx(x, p, q, r, s, t, a):
    """
    Hitung nilai f(x) berdasarkan posisi x terhadap titik sambung a.

    Cabang kiri  (x < a) : f(x) = p*x + q
    Cabang kanan (x >= a): f(x) = r*x^2 + s*x + t

    Parameter:
        x, a        : titik yang dievaluasi dan titik sambung
        p, q        : koefisien cabang kiri
        r, s, t     : koefisien cabang kanan

    Kembalikan:
        float — nilai f(x)
    """
    if x < a:
        return float(p * x + q)
    return float(r * x**2 + s * x + t)


def hitung_limit_dan_fa(p, q, r, s, t, a):
    """
    Hitung limit kiri, limit kanan, dan nilai f(a) di titik sambung x = a.

    Limit kiri  = p*a + q           (substitusi langsung ke cabang kiri)
    Limit kanan = r*a^2 + s*a + t   (substitusi langsung ke cabang kanan)
    f(a)        = hitung_fx(a, ...) (pakai cabang kanan karena x = a >= a)

    Kembalikan:
        tuple(float, float, float) — (limit_kiri, limit_kanan, nilai_fa)
    """
    limit_kiri  = float(p * a + q)
    limit_kanan = float(r * a**2 + s * a + t)
    nilai_fa    = hitung_fx(a, p, q, r, s, t, a)

    return limit_kiri, limit_kanan, nilai_fa


def cek_kekontinuan(limit_kiri, limit_kanan, nilai_fa, a=None):
    """
    Periksa apakah fungsi kontinu di x = a menggunakan 3 syarat kekontinuan
    secara berurutan:

        Syarat 1 — f(a) ada (terdefinisi dan berhingga)
        Syarat 2 — limit ada: limit kiri == limit kanan
        Syarat 3 — nilai limit == f(a)

    Parameter:
        limit_kiri, limit_kanan : hasil dari hitung_limit_dan_fa()
        nilai_fa                : nilai f(a)
        a                       : titik sambung (opsional, untuk teks alasan)

    Kembalikan:
        tuple(bool, str) — (status_kontinu, kalimat_alasan)
    """
    teks_a      = _format_angka(a) if a is not None else "a"
    teks_kiri   = _format_angka(limit_kiri)
    teks_kanan  = _format_angka(limit_kanan)
    teks_fa     = _format_angka(nilai_fa)

    # Syarat 1: f(a) harus terdefinisi
    if not _bilangan_valid(nilai_fa):
        return (
            False,
            f"Fungsi TIDAK KONTINU di x = {teks_a} — "
            "Syarat 1 gagal: f(a) tidak terdefinisi.",
        )

    # Syarat 2: limit kiri harus sama dengan limit kanan
    if not _bilangan_valid(limit_kiri) or not _bilangan_valid(limit_kanan):
        return (
            False,
            f"Fungsi TIDAK KONTINU di x = {teks_a} — "
            "Syarat 2 gagal: limit kiri atau limit kanan tidak terdefinisi.",
        )

    if abs(float(limit_kiri) - float(limit_kanan)) >= TOLERANSI:
        return (
            False,
            f"Fungsi TIDAK KONTINU di x = {teks_a} — "
            f"Syarat 2 gagal: Limit Kiri ({teks_kiri}) ≠ Limit Kanan ({teks_kanan}). "
            "Terjadi loncatan pada kurva.",
        )

    nilai_limit = float(limit_kiri)
    teks_limit  = _format_angka(nilai_limit)

    # Syarat 3: nilai limit harus sama dengan f(a)
    if abs(nilai_limit - float(nilai_fa)) >= TOLERANSI:
        return (
            False,
            f"Fungsi TIDAK KONTINU di x = {teks_a} — "
            f"Syarat 3 gagal: limit ({teks_limit}) ≠ f(a) ({teks_fa}).",
        )

    # Semua syarat terpenuhi
    return (
        True,
        f"Fungsi KONTINU di x = {teks_a} karena memenuhi ketiga syarat: "
        f"(1) f(a) = {teks_fa} ada, "
        f"(2) Limit Kiri = Limit Kanan = {teks_limit}, "
        f"(3) nilai limit = f(a).",
    )


def buat_tabel_pendekatan(p, q, r, s, t, a):
    """
    Buat tabel pendekatan nilai f(x) saat x mendekati titik sambung a
    dari sisi kiri dan kanan.

    Titik yang digunakan:
        Kiri : a-0.1, a-0.01, a-0.001
        Kanan: a+0.001, a+0.01, a+0.1

    Kembalikan:
        list[dict] — setiap dict berisi:
            "Nilai x"         : float, titik x yang dievaluasi
            "Arah Pendekatan" : str, keterangan arah
            "Nilai f(x)"      : float, hasil f(x) di titik tersebut
    """
    titik_kiri  = [a - 0.1,   a - 0.01,  a - 0.001]
    titik_kanan = [a + 0.001, a + 0.01,  a + 0.1  ]

    tabel = []

    for x in titik_kiri:
        tabel.append(_buat_baris(x, p, q, r, s, t, a, arah="Dari Kiri (x < a)"))

    for x in titik_kanan:
        tabel.append(_buat_baris(x, p, q, r, s, t, a, arah="Dari Kanan (x > a)"))

    return tabel


# ---------------------------------------------------------------------------
# FUNGSI PEMBANTU (PRIVATE)
# ---------------------------------------------------------------------------

def _bilangan_valid(nilai):
    """
    Periksa apakah nilai adalah bilangan real yang berhingga (bukan None,
    bukan bool, bukan NaN, bukan tak hingga).

    Kembalikan:
        bool
    """
    if nilai is None or isinstance(nilai, bool):
        return False
    try:
        return float(nilai) == float(nilai) and abs(float(nilai)) != float("inf")
    except (TypeError, ValueError):
        return False


def _format_angka(nilai):
    """
    Bulatkan float ke 6 desimal dan kembalikan sebagai string.
    Digunakan agar teks alasan tidak menampilkan angka terlalu panjang.

    Kembalikan:
        str
    """
    return str(round(float(nilai), 6))


def _buat_baris(x, p, q, r, s, t, a, arah):
    """
    Buat satu baris data tabel pendekatan untuk titik x.

    Kembalikan:
        dict — {"Nilai x", "Arah Pendekatan", "Nilai f(x)"}
    """
    return {
        "Nilai x"         : round(float(x), 6),
        "Arah Pendekatan" : arah,
        "Nilai f(x)"      : round(hitung_fx(x, p, q, r, s, t, a), 6),
    }
