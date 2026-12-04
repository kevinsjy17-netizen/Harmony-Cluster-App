!pip install -q streamlit 

%%writefile app.py
import streamlit as st

st.set_page_config(page_title="Summarecon Dahlia Smart Home", page_icon="🏡")

st.title("🏡 Summarecon Dahlia Smart Home")
st.subheader("Dashboard pemantauan energi dan air rumah tangga")

# Menggunakan Tab agar tampilan lebih ringkas dan tidak memanjang ke bawah
tab_listrik, tab_air = st.tabs(["⚡ Energi Listrik", "💧 Konsumsi Air"])

with tab_listrik:
    st.subheader("Estimasi Penggunaan Listrik")
    
    # Membagi input menjadi 2 kolom agar lebih rapi
    col1, col2 = st.columns(2)
    with col1:
        jumlah_ac = st.number_input("Jumlah AC", 0, 10)
        durasi_ac = st.slider("Durasi AC", 0, 24)
    with col2:
        jumlah_lampu = st.number_input("Jumlah Lampu", 0, 30)
        durasi_lampu = st.slider("Durasi Lampu", 0, 24)
        
    daya_lain = st.number_input("Daya Perangkat Lainnya (Watt)", 0, 2000)

    if st.button("Hitung Estimasi Listrik", use_container_width=True):
        kwh_ac = (jumlah_ac * 150 * durasi_ac) * 30 / 1000
        kwh_lampu = (jumlah_lampu * 15 * durasi_lampu) * 30 / 1000
        kwh_lain = (daya_lain * 4) * 30 / 1000

        total_kwh = kwh_ac + kwh_lampu + kwh_lain
        biaya = total_kwh * 1500

        st.metric("Estimasi Biaya Sebulan", f"Rp {biaya:,.0f}", f"{total_kwh:.1f} kWh")

        st.bar_chart({
            "AC (HVAC)": kwh_ac,
            "Lampu": kwh_lampu,
            "Lainnya": kwh_lain
        })

        if biaya > 1000000:
            st.warning("⚠️ Awas! Tagihan listrik berpotensi bengkak.")
        else:
            st.success("✅ Penggunaan listrik tergolong ramah lingkungan.")

with tab_air:
    st.subheader("Pemantauan Konsumsi Air")
    
    col_air1, col_air2 = st.columns(2)
    with col_air1:
        total_penghuni = st.number_input("Jumlah Penghuni", min_value=1, value=3)
    with col_air2:
        water_flow = st.slider("Pemakaian Air Harian (Liter)", 1, 1000, 150)

    if st.button("Cek Konsumsi Air", use_container_width=True):
        air_per_orang = water_flow / total_penghuni
        st.metric("Rata-rata Pemakaian per Orang", f"{air_per_orang:.0f} Liter/hari")

        if air_per_orang > 150:
            st.warning("⚠️ Penggunaan air berlebih. Segera matikan keran jika tidak dipakai.")
        else:
            st.success("✅ Penggunaan air sangat hemat dan ramah lingkungan.")
