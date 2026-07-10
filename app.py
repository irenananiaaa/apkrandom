import streamlit as st

# =========================
# Konfigurasi Halaman
# =========================
st.set_page_config(
    page_title="Rekomendasi Wisata Daerah",
    page_icon="🌍",
    layout="wide"
)

# =========================
# Data Wisata
# =========================
wisata = [
    {
        "nama": "Pantai Kuta",
        "daerah": "Bali",
        "kategori": "Pantai",
        "harga": 50000,
        "rating": 4.8,
        "deskripsi": "Pantai terkenal dengan pemandangan matahari terbenam."
    },
    {
        "nama": "Tanah Lot",
        "daerah": "Bali",
        "kategori": "Budaya",
        "harga": 60000,
        "rating": 4.9,
        "deskripsi": "Pura yang berdiri di atas batu karang."
    },
    {
        "nama": "Candi Borobudur",
        "daerah": "Yogyakarta",
        "kategori": "Sejarah",
        "harga": 50000,
        "rating": 4.9,
        "deskripsi": "Candi Buddha terbesar di dunia."
    },
    {
        "nama": "Malioboro",
        "daerah": "Yogyakarta",
        "kategori": "Belanja",
        "harga": 0,
        "rating": 4.7,
        "deskripsi": "Pusat belanja dan kuliner khas Yogyakarta."
    },
    {
        "nama": "Gunung Bromo",
        "daerah": "Jawa Timur",
        "kategori": "Alam",
        "harga": 350000,
        "rating": 4.9,
        "deskripsi": "Destinasi favorit untuk menikmati sunrise."
    },
    {
        "nama": "Kawah Ijen",
        "daerah": "Jawa Timur",
        "kategori": "Alam",
        "harga": 100000,
        "rating": 4.8,
        "deskripsi": "Terkenal dengan fenomena Blue Fire."
    },
    {
        "nama": "Ancol",
        "daerah": "Jakarta",
        "kategori": "Hiburan",
        "harga": 75000,
        "rating": 4.6,
        "deskripsi": "Kawasan wisata keluarga di Jakarta."
    }
]

# =========================
# Judul
# =========================
st.title("🌍 Aplikasi Rekomendasi Wisata Daerah")
st.write("Temukan destinasi wisata sesuai dengan preferensi Anda.")

# =========================
# Sidebar
# =========================
st.sidebar.header("Filter Wisata")

daerah_list = ["Semua"] + sorted(list(set([w["daerah"] for w in wisata])))
kategori_list = ["Semua"] + sorted(list(set([w["kategori"] for w in wisata])))

pilih_daerah = st.sidebar.selectbox("Daerah", daerah_list)
pilih_kategori = st.sidebar.selectbox("Kategori", kategori_list)

budget = st.sidebar.slider(
    "Budget Maksimal (Rp)",
    0,
    500000,
    100000,
    10000
)

rating = st.sidebar.slider(
    "Rating Minimum",
    1.0,
    5.0,
    4.0,
    0.1
)

st.sidebar.markdown("---")
st.sidebar.subheader("📋 Daftar Wisata")

for w in wisata:
    st.sidebar.write(f"**{w['nama']}**")
    st.sidebar.caption(f"{w['daerah']} | ⭐ {w['rating']}")

# =========================
# Proses Filter
# =========================
hasil = []

for w in wisata:
    if pilih_daerah != "Semua" and w["daerah"] != pilih_daerah:
        continue

    if pilih_kategori != "Semua" and w["kategori"] != pilih_kategori:
        continue

    if w["harga"] > budget:
        continue

    if w["rating"] < rating:
        continue

    hasil.append(w)

# =========================
# Hasil Rekomendasi
# =========================
st.header("📍 Rekomendasi Wisata")

if len(hasil) == 0:
    st.warning("Tidak ada wisata yang sesuai.")
else:
    hasil.sort(key=lambda x: x["rating"], reverse=True)

    for w in hasil:
        st.container()

        st.subheader(w["nama"])

        col1, col2, col3 = st.columns(3)

        col1.metric("Daerah", w["daerah"])
        col2.metric("Harga", f"Rp {w['harga']:,}")
        col3.metric("Rating", f"⭐ {w['rating']}")

        st.write("**Kategori:**", w["kategori"])
        st.write(w["deskripsi"])

        st.divider()
