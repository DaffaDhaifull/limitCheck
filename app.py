"""
File app.py
Aplikasi web interaktif menggunakan Streamlit dan Matplotlib untuk menguji
dan memvisualisasikan kekontinuan fungsi potongan (piecewise function).
"""

import streamlit as st
import matplotlib.pyplot as plt
import hitung


def inisialisasi_state():
    """
    Menyiapkan nilai awal parameter p, q, r, s, t, dan a di st.session_state
    menggunakan nilai Preset 1 (Kontinu) saat aplikasi pertama kali dibuka.
    """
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


def terapkan_preset(p_baru, q_baru, r_baru, s_baru, t_baru, a_baru):
    """
    Mengubah seluruh nilai parameter input di sidebar sesuai preset yang dipilih.
    """
    st.session_state["p"] = float(p_baru)
    st.session_state["q"] = float(q_baru)
    st.session_state["r"] = float(r_baru)
    st.session_state["s"] = float(s_baru)
    st.session_state["t"] = float(t_baru)
    st.session_state["a"] = float(a_baru)


def format_angka(nilai):
    """
    Membulatkan angka float agar tampil bersih tanpa koma berlebih.
    """
    return str(round(float(nilai), 4))


def buat_latex_fungsi(p, q, r, s, t, a):
    """
    Membentuk string LaTeX untuk menampilkan rumus fungsi potongan
    sesuai nilai parameter yang sedang diuji oleh pengguna.
    """
    bagian_kiri = f"{format_angka(p)}x + ({format_angka(q)})"
    bagian_kanan = f"{format_angka(r)}x^2 + ({format_angka(s)})x + ({format_angka(t)})"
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


def buat_grafik_fungsi(p, q, r, s, t, a, limit_kiri, nilai_fa):
    """
    Membuat grafik Matplotlib untuk memvisualisasikan kurva kiri [a - 3, a)
    dan kurva kanan [a, a + 3] beserta titik berlubang, titik penuh, dan garis x = a.
    """
    # List kosong untuk menyimpan koordinat kurva bagian kiri pada rentang [a - 3, a)
    x_kiri = []
    y_kiri = []
    langkah_kiri = 0.02
    x_sekarang = a - 3.0

    # Perulangan while untuk mengisi titik-titik kurva kiri selama x < a
    while x_sekarang < a:
        x_kiri.append(x_sekarang)
        y_kiri.append(hitung.hitung_fx(x_sekarang, p, q, r, s, t, a))
        x_sekarang = x_sekarang + langkah_kiri

    # List kosong untuk menyimpan koordinat kurva bagian kanan pada rentang [a, a + 3]
    x_kanan = []
    y_kanan = []
    jumlah_titik_kanan = 150

    # Perulangan for untuk mengisi titik-titik kurva kanan dari x = a hingga x = a + 3
    for indeks in range(jumlah_titik_kanan + 1):
        x_titik = a + indeks * (3.0 / jumlah_titik_kanan)
        x_kanan.append(x_titik)
        y_kanan.append(hitung.hitung_fx(x_titik, p, q, r, s, t, a))

    # Membuat kanvas grafik Matplotlib
    fig, ax = plt.subplots(figsize=(8, 5))

    # Menggambar kurva kiri berwarna biru dengan titik berlubang di (a, limit_kiri)
    ax.plot(x_kiri, y_kiri, color="blue", linewidth=2, label="Kurva Kiri: px + q (x < a)")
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
        label="Limit Kiri di x = a (titik berlubang)",
    )

    # Menggambar kurva kanan berwarna merah-oranye dengan titik penuh di (a, nilai_fa)
    ax.plot(x_kanan, y_kanan, color="orangered", linewidth=2, label="Kurva Kanan: rx² + sx + t (x >= a)")
    ax.plot(
        [a],
        [nilai_fa],
        marker="o",
        markersize=7,
        color="orangered",
        linestyle="None",
        zorder=5,
        label="Nilai f(a) (titik penuh)",
    )

    # Menambahkan garis putus-putus vertikal di titik sambung x = a
    ax.axvline(
        x=a,
        color="gray",
        linestyle="--",
        linewidth=1.5,
        label="Garis Sambung x = " + format_angka(a),
    )

    # Menambahkan judul grafik, label sumbu, grid, dan legenda
    ax.set_title("Grafik Kekontinuan Fungsi Potongan di Sekitar x = " + format_angka(a))
    ax.set_xlabel("Nilai x")
    ax.set_ylabel("Nilai f(x)")
    ax.grid(True, linestyle=":", alpha=0.7)
    ax.legend()

    return fig


def main():
    """
    Fungsi utama yang mengatur seluruh tampilan antarmuka web Streamlit.
    """
    st.set_page_config(page_title="Cek Kekontinuan Fungsi Potongan", layout="centered")

    # Menyiapkan nilai default parameter di session_state
    inisialisasi_state()

    # Judul utama aplikasi dan deskripsi singkat
    st.title("Analisis Kekontinuan Fungsi Potongan")
    st.write(
        "Aplikasi interaktif untuk memeriksa apakah suatu fungsi potongan "
        "bersifat kontinu atau tidak kontinu pada titik sambung x = a."
    )

    # --- BAGIAN SIDEBAR: PRESET & INPUT PARAMETER ---
    st.sidebar.header("Pengaturan Parameter")
    st.sidebar.subheader("Tombol Preset Pengujian")

    # 3 tombol preset untuk memudahkan pengujian kasus
    if st.sidebar.button("Preset 1: Kontinu", use_container_width=True):
        terapkan_preset(1.0, 1.0, 1.0, 0.0, -1.0, 2.0)

    if st.sidebar.button("Preset 2: Tidak Kontinu (Loncatan)", use_container_width=True):
        terapkan_preset(1.0, 0.0, 1.0, 0.0, 2.0, 1.0)

    if st.sidebar.button("Preset 3: Kasus Wajib (r = 0)", use_container_width=True):
        terapkan_preset(3.0, -1.0, 0.0, 2.0, 1.0, 0.0)

    st.sidebar.divider()
    st.sidebar.subheader("Input Koefisien & Titik Sambung")

    # Input angka bertipe float untuk masing-masing parameter
    p = float(st.sidebar.number_input("p (bagian kiri: px + q)", step=0.5, format="%.2f", key="p"))
    q = float(st.sidebar.number_input("q (bagian kiri: px + q)", step=0.5, format="%.2f", key="q"))
    r = float(st.sidebar.number_input("r (bagian kanan: rx² + sx + t)", step=0.5, format="%.2f", key="r"))
    s = float(st.sidebar.number_input("s (bagian kanan: rx² + sx + t)", step=0.5, format="%.2f", key="s"))
    t = float(st.sidebar.number_input("t (bagian kanan: rx² + sx + t)", step=0.5, format="%.2f", key="t"))
    a = float(st.sidebar.number_input("Titik sambung (a)", step=0.5, format="%.2f", key="a"))

    # --- BAGIAN UTAMA 1: TAMPILAN RUMUS FUNGSI ---
    st.subheader("Rumus Fungsi Potongan yang Diuji")
    st.latex(r"f(x) = \begin{cases} px + q, & \text{jika } x < a \\ rx^2 + sx + t, & \text{jika } x \ge a \end{cases}")
    st.write("Dengan nilai parameter saat ini:")
    st.latex(buat_latex_fungsi(p, q, r, s, t, a))

    # --- BAGIAN UTAMA 2: PERHITUNGAN & METRIK ---
    limit_kiri, limit_kanan, nilai_fa = hitung.hitung_limit_dan_fa(p, q, r, s, t, a)
    status_kontinu, alasan = hitung.cek_kekontinuan(limit_kiri, limit_kanan, nilai_fa)

    st.subheader("Hasil Perhitungan di Titik x = " + format_angka(a))
    kolom1, kolom2, kolom3 = st.columns(3)
    kolom1.metric("Nilai f(a)", format_angka(nilai_fa))
    kolom2.metric("Limit Kiri (x -> a-)", format_angka(limit_kiri))
    kolom3.metric("Limit Kanan (x -> a+)", format_angka(limit_kanan))

    # --- BAGIAN UTAMA 3: KESIMPULAN KEKONTINUAN ---
    st.subheader("Kesimpulan Kekontinuan")
    if status_kontinu:
        st.success(alasan)
    else:
        st.error(alasan)

    # --- BAGIAN UTAMA 4: TABEL PENDEKATAN NILAI ---
    st.subheader("Tabel Pendekatan Nilai di Sekitar x = " + format_angka(a))
    data_tabel = hitung.buat_tabel_pendekatan(p, q, r, s, t, a)
    st.table(data_tabel)

    # --- BAGIAN UTAMA 5: VISUALISASI GRAFIK ---
    st.subheader("Visualisasi Grafik Fungsi Potongan")
    fig = buat_grafik_fungsi(p, q, r, s, t, a, limit_kiri, nilai_fa)
    st.pyplot(fig)
    plt.close(fig)


if __name__ == "__main__":
    main()
