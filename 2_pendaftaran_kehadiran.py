import pandas as pd
import streamlit as st

# = subsistem 3 pendaftaran dan kehadiran peserta =
st.title("Pendaftaran dan Kehadiran Peserta")

if not st.session_state.get("login"):
    st.warning("Silakan login dulu di halaman 'app'")
    st.stop()

jadwal = st.session_state.jadwal
peserta = st.session_state.peserta

if len(jadwal) == 0:
    st.info("Belum ada kegiatan. Tambahkan dulu di menu Jadwal Kegiatan.")
    st.stop()

# pendaftaran peserta
st.subheader("Pendaftaran Peserta")
nama = st.text_input("Nama peserta")
usia = st.number_input("Usia (tahun)", min_value=0, max_value=100, step=1)
kategori = st.selectbox("Kategori", ["Balita", "Ibu Hamil", "Lansia"])
kegiatan = st.selectbox("Kegiatan yang diikuti", jadwal["Kegiatan"])

if st.button("Daftar"):
    if nama == "":
        st.error("Nama peserta harus diisi")
    else:
        baru = pd.DataFrame({
            "Nama": [nama],
            "Usia": [usia],
            "Kategori": [kategori],
            "Kegiatan": [kegiatan],
            "Kehadiran": ["Belum"],
        })
        st.session_state.peserta = pd.concat([peserta, baru], ignore_index=True)
        st.rerun()

# kehadiran peserta
st.subheader("Catat Kehadiran")
if len(peserta) == 0:
    st.info("Belum ada peserta terdaftar.")
else:
    daftar = (peserta["Nama"] + " - " + peserta["Kegiatan"]).tolist()
    pilih = st.selectbox("Pilih peserta", daftar)
    status = st.radio("Status", ["Hadir", "Tidak Hadir"])
    if st.button("Simpan Kehadiran"):
        baris = daftar.index(pilih)
        st.session_state.peserta.loc[baris, "Kehadiran"] = status
        st.rerun()

st.subheader("Daftar Peserta")
st.dataframe(st.session_state.peserta)
