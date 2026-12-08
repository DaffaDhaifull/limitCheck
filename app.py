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

    # Judul utama aplikasi dan deskripsi singkat yang mudah dipahami awam
    st.title("Analisis Kekontinuan Fungsi Potongan")

    st.write(
        "Aplikasi interaktif untuk memeriksa apakah kurva bagian kiri dan kanan "
        "tersambung mulus (**kontinu**) atau terputus/melompat (**tidak kontinu**) "
        "di titik sambung x = a."
    )

    # --- BAGIAN UTAMA 1: RUMUS FUNGSI & PENGATURAN PARAMETER (TERPADU) ---
    with st.container(border=True):
        st.subheader("Rumus Fungsi & Pengaturan Parameter")
        st.caption(
            "Fungsi potongan memakai dua rumus berbeda yang bertemu di titik batas x = a. "
            "Ubah angka parameter di bawah untuk langsung melihat perubahan rumus dan hasilnya."
        )

        # Wadah khusus agar rumus pola umum dan rumus parameter saat ini tampil
        # berdekatan tepat di atas input, menggunakan nilai terbaru hasil input pengguna.
        wadah_rumus = st.container()

        st.divider()

        # Kelompok 1: Titik Sambung (a)
        st.markdown("**1. Titik Sambung (Batas Pertemuan Kurva)**")
        kol_a, kol_info_a = st.columns([1, 2])
        a = float(
            kol_a.number_input(
                "Titik sambung (a)",
                step=0.5,
                format="%.2f",
                key="a",
                help="Batas nilai x tempat rumus kiri berganti menjadi rumus kanan.",
            )
        )
        with kol_info_a:
            st.info(
                f"Untuk **x < {format_angka(a)}** dipakai rumus kiri, "
                f"sedangkan untuk **x >= {format_angka(a)}** dipakai rumus kanan."
            )

        # Kelompok 2: Parameter Bagian Kiri (px + q)
        st.markdown("**2. Bagian Kiri (Garis Lurus: px + q, untuk x < a)**")
        kol_p, kol_q = st.columns(2)
        p = float(
            kol_p.number_input(
                "p (kemiringan garis kiri)",
                step=0.5,
                format="%.2f",
                key="p",
                help="Mengatur seberapa miring garis di sebelah kiri.",
            )
        )
        q = float(
            kol_q.number_input(
                "q (posisi naik/turun garis kiri)",
                step=0.5,
                format="%.2f",
                key="q",
                help="Menggeser garis kiri ke atas atau ke bawah.",
            )
        )

        # Kelompok 3: Parameter Bagian Kanan (rx² + sx + t)
        st.markdown("**3. Bagian Kanan (Kurva Kuadrat: rx² + sx + t, untuk x >= a)**")
        kol_r, kol_s, kol_t = st.columns(3)
        r = float(
            kol_r.number_input(
                "r (kelengkungan x²)",
                step=0.5,
                format="%.2f",
                key="r",
                help="Mengatur kelengkungan kurva kanan. Isi 0 jika ingin berbentuk garis lurus.",
            )
        )
        s = float(
            kol_s.number_input(
                "s (kemiringan x)",
                step=0.5,
                format="%.2f",
                key="s",
                help="Koefisien x pada bagian kanan.",
            )
        )
        t = float(
            kol_t.number_input(
                "t (posisi naik/turun kurva)",
                step=0.5,
                format="%.2f",
                key="t",
                help="Menggeser kurva kanan ke atas atau ke bawah.",
            )
        )

        # Mengisi wadah rumus di bagian atas kartu agar langsung terlihat bersama parameter
        with wadah_rumus:
            st.markdown("**Rumus Fungsi Potongan yang Diuji (Pola Umum)**")
            st.latex(
                r"f(x) = \begin{cases} px + q, & \text{jika } x < a \\ rx^2 + sx + t, & \text{jika } x \ge a \end{cases}"
            )
            st.markdown("**Rumus dengan Nilai Parameter Saat Ini**")
            st.latex(buat_latex_fungsi(p, q, r, s, t, a))

    # --- BAGIAN UTAMA 2: PERHITUNGAN & METRIK ---
    limit_kiri, limit_kanan, nilai_fa = hitung.hitung_limit_dan_fa(p, q, r, s, t, a)
    status_kontinu, alasan = hitung.cek_kekontinuan(limit_kiri, limit_kanan, nilai_fa, a)

    kolom1, kolom2, kolom3 = st.columns(3)
    kolom1.metric(
        "Nilai f(a)",
        format_angka(nilai_fa),
        help="Nilai fungsi tepat di titik batas x = a (dihitung dari rumus kanan).",
    )
    kolom2.metric(
        "Limit Kiri (x -> a-)",
        format_angka(limit_kiri),
        help="Nilai yang dituju kurva biru saat mendekati batas dari sebelah kiri (x < a).",
    )
    kolom3.metric(
        "Limit Kanan (x -> a+)",
        format_angka(limit_kanan),
        help="Nilai yang dituju kurva oranye saat mendekati batas dari sebelah kanan (x >= a).",
    )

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

    # --- BAGIAN UTAMA 4: TABEL PENDEKATAN NILAI ---
    st.subheader("Tabel Pendekatan Nilai di Sekitar x = " + format_angka(a))
    st.caption("Menunjukkan perubahan nilai f(x) ketika x semakin mendekati titik batas dari kiri dan kanan.")
    data_tabel = hitung.buat_tabel_pendekatan(p, q, r, s, t, a)
    st.table(data_tabel)

    # --------------------------------------------------------
    # G. VISUALISASI GRAFIK FUNGSI POTONGAN
    # --------------------------------------------------------

    st.subheader("Visualisasi Grafik Fungsi Potongan")
    st.caption(
        "Fungsi tersambung mulus (kontinu) jika titik berlubang biru (ujung kurva kiri) "
        "tepat bertemu dengan titik penuh oranye (awal kurva kanan) pada garis putus-putus abu-abu."
    )
    fig = buat_grafik_fungsi(p, q, r, s, t, a, limit_kiri, nilai_fa)
    st.pyplot(fig)

    plt.close(fig)


# ============================================================
# 5. EKSEKUSI PROGRAM
# ============================================================

if __name__ == "__main__":
    main()
