import streamlit as st
import pandas as pd

# Konfigurasi halaman
st.set_page_config(
    page_title="Rekomendasi Wisata Daerah",
    page_icon="🌍",
    layout="wide"
)

# Membaca data
df = pd.read_csv("wisata.csv")

st.title("🌍 Aplikasi Rekomendasi Wisata Daerah")
st.write("Temukan destinasi wisata terbaik sesuai preferensi Anda.")

# Sidebar
st.sidebar.header("Filter Wisata")

daerah = st.sidebar.selectbox(
    "Pilih Daerah",
    ["Semua"] + sorted(df["Daerah"].unique().tolist())
)

kategori = st.sidebar.selectbox(
    "Kategori",
    ["Semua"] + sorted(df["Kategori"].unique().tolist())
)

budget = st.sidebar.slider(
    "Budget Maksimal (Rp)",
    0,
    500000,
    100000,
    step=10000
)

rating = st.sidebar.slider(
    "Rating Minimal",
    1.0,
    5.0,
    4.0,
    step=0.1
)

# Filter data
hasil = df.copy()

if daerah != "Semua":
    hasil = hasil[hasil["Daerah"] == daerah]

if kategori != "Semua":
    hasil = hasil[hasil["Kategori"] == kategori]

hasil = hasil[
    (hasil["Harga"] <= budget) &
    (hasil["Rating"] >= rating)
]

st.subheader("Hasil Rekomendasi")

if hasil.empty:
    st.warning("Tidak ada wisata yang sesuai dengan kriteria.")
else:
    hasil = hasil.sort_values("Rating", ascending=False)

    for _, row in hasil.iterrows():
        with st.container():
            st.markdown(f"## 📍 {row['Nama']}")
            col1, col2, col3 = st.columns(3)

            col1.metric("Daerah", row["Daerah"])
            col2.metric("Harga", f"Rp {row['Harga']:,}")
            col3.metric("⭐ Rating", row["Rating"])

            st.write(f"**Kategori:** {row['Kategori']}")
            st.write(row["Deskripsi"])

            st.divider()

st.subheader("Data Wisata")
st.dataframe(df, use_container_width=True)