import streamlit as st

st.title("Kalkulator Sederhana")

# Input angka
angka1 = st.number_input("Masukkan angka pertama:", value=0.0)
angka2 = st.number_input("Masukkan angka kedua:", value=0.0)

# Pilih operasi
operasi = st.selectbox("Pilih operasi:", ["Tambah", "Kurang", "Kali", "Bagi"])

# Tombol hitung
if st.button("Hitung"):
    if operasi == "Tambah":
        hasil = angka1 + angka2
    elif operasi == "Kurang":
        hasil = angka1 - angka2
    elif operasi == "Kali":
        hasil = angka1 * angka2
    else:  # Bagi
        if angka2 == 0:
            hasil = "Error: Pembagi tidak boleh 0!"
        else:
            hasil = angka1 / angka2

    st.success(f"Hasil: {hasil}")
