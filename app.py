# Aplikasi web interaktif menggunakan Streamlit dan Matplotlib
# untuk menguji dan memvisualisasikan kekontinuan fungsi potongan.

import streamlit as st
import matplotlib.pyplot as plt
import hitung

# ============================================================
# 1. INISIALISASI SESSION STATE
# ============================================================

def inisialisasi_state():
    # Menyiapkan nilai awal parameter p, q, r, s, t, dan a
    # pada session_state saat aplikasi pertama kali dijalankan.

    nilai_awal = {
        "p": 1.0,
        "q": 1.0,
        "r": 1.0,
        "s": 0.0,
        "t": -1.0,
        "a": 2.0,
    }

    for kunci, nilai in nilai_awal.items():
        if kunci not in st.session_state:
            st.session_state[kunci] = nilai


# ============================================================
# 2. FUNGSI BANTU
# ============================================================

def format_angka(nilai):
    # Membulatkan angka float hingga 4 angka di belakang koma
    # agar hasil ditampilkan lebih rapi.

    return str(round(float(nilai), 4))


def buat_latex_fungsi(p, q, r, s, t, a):

    # Membentuk rumus LaTeX fungsi potongan berdasarkan
    # nilai parameter yang dimasukkan pengguna.

    bagian_kiri = f"{format_angka(p)}x + ({format_angka(q)})"

    bagian_kanan = (
        f"{format_angka(r)}x^2 + "
        f"({format_angka(s)})x + "
        f"({format_angka(t)})"
    )

    titik_a = format_angka(a)

    rumus_latex = (
        r"f(x) = \begin{cases} "
        + bagian_kiri
        + r", & \text{jika } x < "
        + titik_a
        + r" \\ "
        + bagian_kanan
        + r", & \text{jika } x \ge "
        + titik_a
        + r" \end{cases}"
    )

    return rumus_latex


# ============================================================
# 3. PEMBUATAN GRAFIK FUNGSI
# ============================================================

def buat_grafik_fungsi(
    p, q, r, s, t, a, limit_kiri, nilai_fa
):

    # Membuat grafik fungsi potongan menggunakan Matplotlib.

    # Kurva kiri  : [a - 3, a)
    # Kurva kanan : [a, a + 3]

    # Grafik dilengkapi dengan:
    # - Kurva kiri berwarna biru.
    # - Kurva kanan berwarna merah-oranye.
    # - Titik berlubang untuk limit kiri.
    # - Titik penuh untuk nilai f(a).
    # - Garis vertikal putus-putus pada x = a.

    # Menghitung koordinat kurva bagian kiri
    x_kiri = []
    y_kiri = []

    langkah_kiri = 0.02
    x_sekarang = a - 3.0

    while x_sekarang < a:
        x_kiri.append(x_sekarang)

        y_kiri.append(
            hitung.hitung_fx(
                x_sekarang, p, q, r, s, t, a
            )
        )

        x_sekarang += langkah_kiri

    # Menghitung koordinat kurva bagian kanan
    x_kanan = []
    y_kanan = []

    jumlah_titik_kanan = 150

    for indeks in range(jumlah_titik_kanan + 1):
        x_titik = a + indeks * (3.0 / jumlah_titik_kanan)

        x_kanan.append(x_titik)

        y_kanan.append(
            hitung.hitung_fx(
                x_titik, p, q, r, s, t, a
            )
        )

    # Membuat kanvas grafik
    fig, ax = plt.subplots(figsize=(8, 5))

    # Menggambar kurva kiri
    ax.plot(
        x_kiri,
        y_kiri,
        color="blue",
        linewidth=2,
        label="Kurva Kiri: px + q (x < a)"
    )

    # Menampilkan titik berlubang pada limit kiri
    ax.plot(
        [a],
        [limit_kiri],
        marker="o",
        markersize=9,
        markerfacecolor="white",
        markeredgecolor="blue",
        markeredgewidth=2,
        linestyle="None",
        zorder=4,
        label="Limit Kiri (titik berlubang)"
    )

    # Menggambar kurva kanan
    ax.plot(
        x_kanan,
        y_kanan,
        color="orangered",
        linewidth=2,
        label="Kurva Kanan: rx² + sx + t (x >= a)"
    )

    # Menampilkan titik penuh pada nilai f(a)
    ax.plot(
        [a],
        [nilai_fa],
        marker="o",
        markersize=7,
        color="orangered",
        linestyle="None",
        zorder=5,
        label="Nilai f(a) (titik penuh)"
    )

    # Menambahkan garis vertikal pada titik sambung
    ax.axvline(
        x=a,
        color="gray",
        linestyle="--",
        linewidth=1.5,
        label=f"Garis Sambung x = {format_angka(a)}"
    )

    # Mengatur judul dan label sumbu
    ax.set_title(
        f"Grafik Kekontinuan Fungsi Potongan "
        f"di Sekitar x = {format_angka(a)}"
    )

    ax.set_xlabel("Nilai x")
    ax.set_ylabel("Nilai f(x)")

    # Menambahkan grid dan legenda
    ax.grid(True, linestyle=":", alpha=0.7)
    ax.legend()

    return fig


# ============================================================
# 4. FUNGSI UTAMA APLIKASI
# ============================================================

def main():

    # Mengatur seluruh proses dan tampilan antarmuka
    # aplikasi Streamlit.

    # Konfigurasi halaman
    st.set_page_config(
        page_title="Cek Kekontinuan Fungsi Potongan",
        layout="centered"
    )

    # Menginisialisasi parameter
    inisialisasi_state()

    # --------------------------------------------------------
    # A. JUDUL DAN DESKRIPSI APLIKASI
    # --------------------------------------------------------

    st.title("Analisis Kekontinuan Fungsi Potongan")

    st.write(
        # "Aplikasi interaktif untuk memeriksa apakah suatu "
        # "fungsi potongan bersifat kontinu atau tidak kontinu "
        # "pada titik sambung x = a."
    )

    # --------------------------------------------------------
    # B. INPUT PARAMETER PADA SIDEBAR
    # --------------------------------------------------------

    st.sidebar.header("Pengaturan Parameter")
    st.sidebar.subheader("Input Koefisien dan Titik Sambung")

    p = float(
        st.sidebar.number_input(
            "p (bagian kiri: px + q)",
            step=0.5,
            format="%.2f",
            key="p"
        )
    )

    q = float(
        st.sidebar.number_input(
            "q (bagian kiri: px + q)",
            step=0.5,
            format="%.2f",
            key="q"
        )
    )

    r = float(
        st.sidebar.number_input(
            "r (bagian kanan: rx² + sx + t)",
            step=0.5,
            format="%.2f",
            key="r"
        )
    )

    s = float(
        st.sidebar.number_input(
            "s (bagian kanan: rx² + sx + t)",
            step=0.5,
            format="%.2f",
            key="s"
        )
    )

    t = float(
        st.sidebar.number_input(
            "t (bagian kanan: rx² + sx + t)",
            step=0.5,
            format="%.2f",
            key="t"
        )
    )

    a = float(
        st.sidebar.number_input(
            "Titik sambung (a)",
            step=0.5,
            format="%.2f",
            key="a"
        )
    )

    # --------------------------------------------------------
    # C. MENAMPILKAN RUMUS FUNGSI POTONGAN
    # --------------------------------------------------------

    st.subheader("Rumus Fungsi Potongan yang Diuji")

    st.latex(
        r"f(x) = \begin{cases} "
        r"px + q, & \text{jika } x < a \\ "
        r"rx^2 + sx + t, & \text{jika } x \ge a "
        r"\end{cases}"
    )

    st.write("Dengan nilai parameter saat ini:")

    st.latex(
        buat_latex_fungsi(p, q, r, s, t, a)
    )

    # --------------------------------------------------------
    # D. PERHITUNGAN LIMIT DAN NILAI FUNGSI
    # --------------------------------------------------------

    limit_kiri, limit_kanan, nilai_fa = (
        hitung.hitung_limit_dan_fa(
            p, q, r, s, t, a
        )
    )

    status_kontinu, alasan = (
        hitung.cek_kekontinuan(
            limit_kiri,
            limit_kanan,
            nilai_fa
        )
    )

    # Menampilkan hasil perhitungan
    st.subheader(
        f"Hasil Perhitungan di Titik x = {format_angka(a)}"
    )

    kolom1, kolom2, kolom3 = st.columns(3)

    kolom1.metric(
        "Nilai f(a)",
        format_angka(nilai_fa)
    )

    kolom2.metric(
        "Limit Kiri (x → a⁻)",
        format_angka(limit_kiri)
    )

    kolom3.metric(
        "Limit Kanan (x → a⁺)",
        format_angka(limit_kanan)
    )

    # --------------------------------------------------------
    # E. KESIMPULAN KEKONTINUAN
    # --------------------------------------------------------

    st.subheader("Kesimpulan Kekontinuan")

    if status_kontinu:
        st.success(alasan)
    else:
        st.error(alasan)

    # --------------------------------------------------------
    # F. TABEL PENDEKATAN NILAI
    # --------------------------------------------------------

    st.subheader(
        f"Tabel Pendekatan Nilai di Sekitar x = {format_angka(a)}"
    )

    data_tabel = hitung.buat_tabel_pendekatan(
        p, q, r, s, t, a
    )

    st.table(data_tabel)

    # --------------------------------------------------------
    # G. VISUALISASI GRAFIK FUNGSI POTONGAN
    # --------------------------------------------------------

    st.subheader("Visualisasi Grafik Fungsi Potongan")

    fig = buat_grafik_fungsi(
        p, q, r, s, t, a, limit_kiri, nilai_fa
    )

    st.pyplot(fig)

    plt.close(fig)


# ============================================================
# 5. EKSEKUSI PROGRAM
# ============================================================

if __name__ == "__main__":
    main()
