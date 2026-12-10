import streamlit as st
import logic

st.set_page_config(page_title="Summarecon Dahlia Smart Home", page_icon="🏡")

st.title("🏡 Summarecon The Flamingo Springs Smart Home")
st.subheader("Home Energy & Water Usage Dashboard")

# Menggunakan Tab agar tampilan lebih ringkas dan tidak memanjang ke bawah
tab_listrik, tab_air = st.tabs(["⚡ Energi Listrik", "💧 Konsumsi Air"])

with tab_listrik:
    st.subheader("Estimasi Penggunaan Listrik")
    if "total_kwh" not in st.session_state:
      st.session_state.total_kwh = 0.0
    if "biaya" not in st.session_state:
      st.session_state.biaya = 0.0
        
    # Membagi input menjadi 2 kolom agar lebih rapi
    col1, col2, col3 = st.columns(3)

    with col1:
      kwh_ac = st.number_input(
          "kWh AC (HVAC ❄🌫)", min_value=0.0, max_value=3000.0, value=180.0, step=10.0
      )
      durasi_AC = st.number_input(
          "Durasi AC", min_value=0.0, max_value=24.0, value=1.0
      )
      jumlah_AC = st.number_input(
          "Jumlah AC", min_value=0.0, max_value=30.0, value=1.0,
      )
        
    with col2:
      kwh_lampu = st.number_input(
          "kWh Lampu 💡🔋", min_value=0.0, max_value=1000.0, value=60.0, step=5.0
      )
      durasi_lampu = st.number_input(
          "Durasi Lampu", min_value=0.0, max_value=24.0, value=1.0,
      )
      jumlah_lampu = st.number_input(
          "Jumlah Lampu", min_value=0.0, max_value=30.0, value=1.0,
      )
        
    with col3:
      kwh_lain = st.number_input(
          "kWh Alat Lain (Others)", min_value=0.0, max_value=2000.0, value=80.0, step=10.0
      )
      jumlah = st.number_input(
          "Jumlah", min_value=0.0, max_value=50.1, value=1.0,
      )
        
    if st.button("Hitung Estimasi Listrik", use_container_width=True):
      st.session_state.total_kwh = kwh_ac + kwh_lampu + kwh_lain
      st.session_state.biaya = st.session_state.total_kwh * 1500

      rata_rata_kwh = (
          st.session_state.total_kwh / jumlah if jumlah > 0 else 0.0
      )
      st.caption(f"Rata-rata pemakaian: {rata_rata_kwh:.1f} kWh")
        
        # Ditaruh tepat setelah st.session_state.biaya
      st.caption("Beban Rata Rata⚡📊")
      st.bar_chart(
          {
            "AC (HVAC)": kwh_ac,
            "Lampu": kwh_lampu,
            "Lainnya": kwh_lain,
          })
        
      st.caption("Durasi Pemakaian⏲📈")  
      st.line_chart(
          {
            "AC (HVAC)": durasi_AC,
            "Lampu": durasi_lampu,
          })

    if st.session_state.biaya > 1000000:
        st.warning("⚠️ Awas! Tagihan listrik berpotensi bengkak.")
    else:
        st.success("✅ Penggunaan listrik tergolong ramah lingkungan.")
        
    st.metric(
        "Estimasi Biaya Sebulan", 
        f"Rp {st.session_state.biaya:,.0f}", 
        f"{st.session_state.total_kwh:.1f} kWh"
    )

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

import altair as alt
import pandas as pd
import streamlit as st
import logic

st.subheader("Preventive Maintenance Monitor")

# Memperluas grid menjadi 5 kolom agar mencakup manajemen filter
(
    col_AC1,
    col_Lampu2,
    col_PamAir3,
    col_WaterPurify4,
    col_Filter5,
) = st.columns(5)

with col_AC1:
  st.caption("HVAC Performance 🌬❄")
  suhu_ruangan = st.slider("Suhu Ruangan C", min_value=0, max_value=38, value=22.7)
  tekanan_freon = st.slider("Tekanan Freon bpsi", min_value=0, max_value=450, value=227.7)
  perf_index = st.slider("HVAC Performance", min_value=0, max_value=100, value=97)

  st.metric("HVAC Performance", value=f"{perf_index}%", delta="+1.5%")
  st.metric("Suhu Ruangan", value=f"{suhu_ruangan} C", delta="+2.0 C (Normal)")
  st.metric("Tekanan Freon", value=f"{tekanan_freon} PSI", delta="-120 PSI")

  if suhu_ruangan >= 26 or tekanan_freon < 120 or perf_index <= 50:
    st.warning("Status: HVAC perlu pemeriksaan preventif sebelum H-5.")
  else:
    st.success("Status: HVAC sangat baik.")

with col_Lampu2:
  st.caption("Lighting Status 💡")
  kesehatan_lampu = st.slider("Kesehatan Lampu lum", min_value=0, max_value=100, value=88)
  status = 1

  if status == 0:
    st.success("Lampu Padam")
  else:
    st.metric(
        "Kesehatan Lampu",
        value=f"{kesehatan_lampu}%",
        delta="-15% (Degradasi)",
    )
    if kesehatan_lampu <= 50:
      st.warning("Lampu mengalami degradasi, segera ganti.")
    else:
      st.success("Lampu menyala optimal.")

with col_PamAir3:
  st.caption("Water Irrigation 🌊")
  performa_mesin = st.slider("Putaran PAM/RPM", min_value=0, max_value=100, value=90)
  waterflow = st.slider("Laju Aliran AIr/LPM", min_value=0, max_value=100, value=78)

  st.metric("Performa PAM", value=f"{performa_mesin}%")
  st.metric("Aliran Air", value=f"{waterflow} L/min")

  if performa_mesin <= 50 or waterflow <= 40:
    st.warning("Sistem irigasi terganggu, jadwalkan teknisi!")
  else:
    st.success("Irigasi berjalan normal.")

with col_WaterPurify4:
  st.caption("Water Quality 💧")
  odor = "Normal"
  taste = "Fresh"
  indikator_organisme = "Negatif"
  kekeruhan = st.slider("Simulasi Kekeruhan", min_value=0, max_value=45, value=4)
  kadar_o2 = st.slider("Tes O2", min_value=0, max_value=100, value=87)
  indikator_ph = st.slider("Simulasi ph air", min_value=0.0, max_value=14.0, value=7)
  

  st.metric("Kejernihan", value=f"{kekeruhan} NTU")
  st.metric("Kadar O2", value=f"{kadar_o2}%")
  st.metric("Sanitasi", value=taste)
  st.metric("pH Air", value=indikator_ph)
  st.metric("Bio Indikator", value=indikator_organisme)

  if (
      kekeruhan <= 5
      and kadar_o2 >= 70
      and 6.5 <= indikator_ph <= 8.5
      and indikator_organisme == "Negatif"
      and taste == "Fresh"
  ):
    st.success("Air Grade A Layak Konsumsi.")
  else:
    st.warning("Kualitas air menurun, alihkan filtrasi.")

# --- KOLOM BARU KELIMA: KESEHATAN MEMBRAN FILTER ---
with col_Filter5:
  st.caption("Membrane Health 🛠️")
  kapasitas_filter = 97  # Persisaan umur pakai filter (%)
  tekanan_membran = 2.4  # Bar

  st.metric(
      "Umur Filter", value=f"{kapasitas_filter}%", delta="-28% (Pemakaian)"
  )
  st.metric("Tekanan Membran", value=f"{tekanan_membran} Bar")

  if kapasitas_filter <= 30 or tekanan_membran > 3.5:
    st.warning(
        "Peringatan: Membran RO kotor/tersumbat, jadwalkan *backwash* atau"
        " ganti cartridge!"
    )
  else:
    st.success("Kondisi membran & filter optimal.")

# --- BAGIAN ANALISIS VISUAL ---
st.markdown("---")
st.subheader("📊 Analisis Visual & Statistik Sistem PropTech")

col_chart1, col_chart2 = st.columns(2)

with col_chart1:
  st.write("**Chart Batang: Parameter Kualitas Air&ventilasi**")
  df_batang = pd.DataFrame({
      "Parameter": ["Kekeruhan", "Kadar O2", "pH Air", "Target Max, Suhu Ruangan, Tekanan Freon"],
      "Nilai": [kekeruhan, kadar_o2, indikator_ph, suhu_ruangan, tekanan_freon, 8.5],
  }).set_index("Parameter")
  st.bar_chart(df_batang, horizontal=True, height=320)

with col_chart2:
  st.write("**Chart Pie: Status Kesehatan Sub-Sistem**")
  df_pie = pd.DataFrame({
      "Komponen": [
          "HVAC",
          "Lighting",
          "PAM Air",
          "Water Purify",
          "Membran Filter",
      ],
      "Skor Kesehatan": [
          round(suhu_ruangan * 3, 1),
          kesehatan_lampu,
          performa_mesin,
          kadar_o2,
          kapasitas_filter,
      ],
  })

  pie_chart = (
      alt.Chart(df_pie)
      .mark_arc(innerRadius=50)
      .encode(
          theta=alt.Theta(field="Skor Kesehatan", type="quantitative"),
          color=alt.Color(field="Komponen", type="nominal"),
          tooltip=["Komponen", "Skor Kesehatan"],
      )
  )
  st.altair_chart(pie_chart, use_container_width=True)
