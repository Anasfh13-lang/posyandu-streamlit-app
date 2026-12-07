import datetime
import pandas as pd
import streamlit as st

# = subsistem 1 hal login =
st.title("Sistem Jadwal Posyandu")

if "login" not in st.session_state:
    st.session_state.login = False

if "jadwal" not in st.session_state:
    hari_ini = datetime.date.today()
    besok = hari_ini + datetime.timedelta(days=1)
    st.session_state.jadwal = pd.DataFrame({
        "Kegiatan": ["Penimbangan Balita", "Pemeriksaan Ibu Hamil"],
        "Tanggal": [hari_ini, besok],
        "Lokasi": ["Balai RW 03", "Balai RW 03"],
    })

if "peserta" not in st.session_state:
    st.session_state.peserta = pd.DataFrame(
        columns=["Nama", "Usia", "Kategori", "Kegiatan", "Kehadiran"]
    )

# form buat login
if st.session_state.login:
    st.success("Anda sudah login sebagai admin")
    st.write("Silakan pilih menu di sebelah kiri.")
    if st.button("Logout"):
        st.session_state.login = False
        st.rerun()
else:
    username = st.text_input("Username")
    password = st.text_input("Password", type="password")
    if st.button("Login"):
        if username == "admin" and password == "admin123":
            st.session_state.login = True
            st.rerun()
        else:
            st.error("Username atau password salah")
    st.caption("Akun: admin / admin123")
