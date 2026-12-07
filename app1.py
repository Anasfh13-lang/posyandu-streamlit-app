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
