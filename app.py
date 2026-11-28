!pip install -q streamlit 

%%writefile app.py
import streamlit as st

st.title(" Welcome To Summarecon Dahlia 🏡🌸")
st.title("Home Energy Usage")

jumlah_AC = st.number_input("Home HVAC (Jumlah AC):", 0, 10, 3)
durasi = st.slider("Lama Durasi AC menyala (jam/hari):", 0, 24, 8)

jumlah_lampu = st.number_input("Lightning systems (Jumlah Lampu):", 0, 30, 10)
durasi_1 = st.slider("Lama Durasi Lampu menyala (jam/hari):", 0, 24, 8)
daya_lain = st.number_input("Others (Total daya lain dalam watt):", 0, 2000, 400)

if st.button("Estimate total!"):
    kwh_ac = (jumlah_AC * 150 * durasi) * 30 / 1000
    kwh_lampu = (jumlah_lampu * 15 * durasi_1) * 30 / 1000
    others = (daya_lain * 4) * 30 / 1000

    kwh_bulan = kwh_ac + kwh_lampu + others
    biaya = kwh_bulan * 1500

    st.metric("Estimasi biaya sebulan", f"Rp {biaya:,.0f}")


    data_grafik = {
        "AC (HVAC)": kwh_ac,
        "lampu": kwh_lampu,
        "Alat_lainnya": others
    }
    st.bar_chart(data_grafik)

    if biaya > 1000000:
        st.warning("Awas Tagihan Bengkak")
    else:
        st.success("Tagihan Anda Ramah Lingkungan")

st.divider()

st.title("Water Consumption")

total_penghuni = st.number_input("Jumlah_Penghuni:", min_value=1, value=3)
waterFlow = st.slider("Jumlah Pemakaian Air harian (Liter)", 1, 1000, 150)

if st.button("Cek Sekarang"):
    air_per_orang = waterFlow / total_penghuni
    st.metric("Usage Total:", f"{air_per_orang:.0f} Liter/hari")

    if air_per_orang > 150:
        st.warning("Kurangi penggunaan air sekarang, matikan kran")
    else:
        st.success("Penggunaan Nya Sangat Ramah Lingkungan")

  !pip install -q streamlit pycloudflared
  !streamlit run app.py &>/content/logs.txt &
  !python -c "import time; from pycloudflared import try_cloudflare; print(try_cloudflare(port=8501)); time.sleep(3600)"
