import streamlit as st
import pandas as pd
import os

# Konfigurasi Halaman
st.set_page_config(page_title="Cafe Satisfaction Survey", icon="☕")

FILENAME = 'feedback_cafe.csv'

def save_data(nama, rasa, pelayanan, suasana, komentar):
    skor_total = (rasa + pelayanan + suasana) / 3
    new_data = pd.DataFrame([{
        'Nama': nama,
        'Rasa': rasa,
        'Pelayanan': pelayanan,
        'Suasana': suasana,
        'Komentar': komentar,
        'Rata-rata': round(skor_total, 2)
    }])
    
    if not os.path.isfile(FILENAME):
        new_data.to_csv(FILENAME, index=False)
    else:
        new_data.to_csv(FILENAME, mode='a', header=False, index=False)

# UI Aplikasi
st.title("☕ Cafe Customer Feedback")
st.write("Masukan Anda sangat berarti bagi peningkatan kualitas layanan kami.")

menu = ["Isi Survei", "Lihat Rekap (Admin)"]
choice = st.sidebar.selectbox("Menu Utama", menu)

if choice == "Isi Survei":
    st.subheader("Form Kepuasan")
    with st.form("survey_form", clear_on_submit=True):
        nama = st.text_input("Nama Anda")
        rasa = st.slider("Kualitas Rasa Menu", 1, 5, 3)
        pelayanan = st.slider("Keramahan Staf", 1, 5, 3)
        suasana = st.slider("Kenyamanan Tempat", 1, 5, 3)
        komentar = st.text_area("Komentar/Saran")
        
        submitted = st.form_submit_button("Kirim Feedback")
        if submitted:
            if nama:
                save_data(nama, rasa, pelayanan, suasana, komentar)
                st.success(f"Terima kasih {nama}, feedback Anda telah tersimpan!")
            else:
                st.error("Mohon isi nama Anda.")

elif choice == "Lihat Rekap (Admin)":
    st.subheader("Data Feedback Pelanggan")
    if os.path.isfile(FILENAME):
        df = pd.read_csv(FILENAME)
        st.dataframe(df)
        st.info(f"Rata-rata Kepuasan Umum: {round(df['Rata-rata'].mean(), 2)} / 5")
    else:
        st.warning("Belum ada data masuk.")
