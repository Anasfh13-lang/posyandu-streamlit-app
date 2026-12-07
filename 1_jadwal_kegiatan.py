import pandas as pd
import streamlit as st

# = subsitem 2 manajemen jadwal kegiatan =
st.title("Manajemen Jadwal Kegiatan")

if not st.session_state.get("login"):
    st.warning("Silakan login dulu di halaman 'app'")
    st.stop()

jadwal = st.session_state.jadwal
st.dataframe(jadwal)

# nambah kegiatan
st.subheader("Tambah Kegiatan")
nama = st.text_input("Nama kegiatan")
tanggal = st.date_input("Tanggal")
lokasi = st.text_input("Lokasi")

if st.button("Tambah"):
    if nama == "" or lokasi == "":
        st.error("Nama kegiatan dan lokasi harus diisi")
    else:
        baru = pd.DataFrame({"Kegiatan": [nama], "Tanggal": [tanggal], "Lokasi": [lokasi]})
        st.session_state.jadwal = pd.concat([jadwal, baru], ignore_index=True)
        st.rerun()

# apus kegiatan
if len(jadwal) > 0:
    st.subheader("Hapus Kegiatan")
    hapus = st.selectbox("Pilih kegiatan", jadwal["Kegiatan"])
    if st.button("Hapus"):
        st.session_state.jadwal = jadwal[jadwal["Kegiatan"] != hapus].reset_index(drop=True)
        st.rerun()
