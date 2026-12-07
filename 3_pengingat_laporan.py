import datetime
import pandas as pd
import streamlit as st

# = subsistem 4: pengingat check-in dan laporan =
st.title("Pengingat Check-in dan Laporan")

if not st.session_state.get("login"):
    st.warning("Silakan login dulu di halaman 'app'")
    st.stop()

jadwal = st.session_state.jadwal
peserta = st.session_state.peserta

# pengingat hari ini dn bsk
st.subheader("Pengingat Check-in")
hari_ini = datetime.date.today()
besok = hari_ini + datetime.timedelta(days=1)
ada = False

for i in range(len(jadwal)):
    tanggal = jadwal.loc[i, "Tanggal"]
    kegiatan = jadwal.loc[i, "Kegiatan"]
    lokasi = jadwal.loc[i, "Lokasi"]
    if tanggal == hari_ini:
        st.warning(f"HARI INI: {kegiatan} di {lokasi}")
        ada = True
    elif tanggal == besok:
        st.info(f"BESOK: {kegiatan} di {lokasi}")
        ada = True

if not ada:
    st.write("Tidak ada kegiatan hari ini atau besok.")

# rekapan laporan per kegiatan
st.subheader("Laporan Kehadiran per Kegiatan")
laporan = []
for kegiatan in jadwal["Kegiatan"]:
    data = peserta[peserta["Kegiatan"] == kegiatan]
    hadir = len(data[data["Kehadiran"] == "Hadir"])
    tidak_hadir = len(data[data["Kehadiran"] == "Tidak Hadir"])
    laporan.append({"Kegiatan": kegiatan, "Hadir": hadir, "Tidak Hadir": tidak_hadir})

if len(laporan) > 0:
    st.table(pd.DataFrame(laporan))
else:
    st.write("Belum ada data.")
