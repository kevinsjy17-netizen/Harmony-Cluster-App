import streamlit as st

st.set_page_config(page_title="Summarecon Dahlia Smart Home", page_icon="🏡")

st.title("🏡 Summarecon The Flamingo Springs Smart Home")
st.subheader("Home Energy & Water Usage Dashboard")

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

import pandas as pd
import streamlit as st

with predictive_maintainance:
  st.subheader("Performance Monitor")

  col_AC1, col_Lampu2, col_PamAir3, col_WaterPurify4 = st.columns(4)

  with col_AC1:
    st.caption("HVAC Performance 🌬❄")

    suhu_ruangan = 24.4
    tekanan_freon = 145.2

    st.metric(
        "Suhu Ruangan", value=f"{suhu_ruangan} C", delta="+2.0 C (Normal)"
    )
    st.metric(
        "Tekanan Freon", value=f"{tekanan_freon} PSI", delta="-120 PSI"
    )

    if suhu_ruangan >= 26 or tekanan_freon < 120:
      st.warning(
          "Status: Hati-hati performa AC sedang ada yang tidak enak, segera"
          " recheck sekarang serta lakukanlah penanganan preventif sebelum"
          " H-5."
      )
    else:
      st.success("Status: Performa AC sedang sangat baik hari ini.")

  with col_Lampu2:
    st.caption("Lighting Status 💡")

    kesehatan_lampu = 85
    status = 1

    if status == 0:
      st.success("My Home Light Is Power Off")
    else:
      st.metric(
          "Kesehatan Lampu",
          value=f"{kesehatan_lampu}%",
          delta="-15% (Degradasi)",
      )

      if kesehatan_lampu <= 50:
        st.warning(
            "Lampu mengalami degradasi, segera ganti unit baru sebelum lampu"
            " mengalami kerusakan parah."
        )
      else:
        st.success("Kondisi lampu sangat sehat & menyala optimal.")

  with col_PamAir3:
    st.caption("Water Irigation Monitor 🌊")

    performa_mesin = 90
    waterflow = 78

    st.metric("Performa PAM Air", value=f"{performa_mesin}%")
    st.metric("Aliran Air", value=f"{waterflow} L/min")

    if performa_mesin <= 50 or waterflow <= 40:
      st.warning(
          "Sistem irigasi pengairan sedang terganggu, Ayo segera jadwalkan"
          " teknisi serta cek unit sebelum kerusakan semakin parah!"
      )
    else:
      st.success("Performa irigasi sangat baik & tetap berjalan biasanya.")

  with col_WaterPurify4:
    st.caption("Water Quality Monitor 💧")

    odor = "Normal"
    taste = "Fresh"
    kekeruhan = 4
    kadar_o2 = 87
    indikator_ph = 7
    indikator_organisme = "Negatif"

    st.metric("Kejernihan", value=f"{kekeruhan} NTU")
    st.metric("Kadar O2", value=f"{kadar_o2}%")
    st.metric("Sanitasi", value=taste)
    st.metric("Tingkat Keasaman", value=indikator_ph)
    st.metric("Bio Indikator", value=indikator_organisme)

    if (
        kekeruhan <= 5
        and kadar_o2 >= 70
        and 6.5 <= indikator_ph <= 8.5
        and indikator_organisme == "Negatif"
        and taste == "Fresh"
    ):
      st.success("Kualitas air Grade A sangat layak untuk dikonsumsi.")
    else:
      st.warning(
          "Awas: Kualitas air mulai menurun, segera ganti filter unit baru &"
          " jadwalkan perbaikan."
      )

# --- TAMBAHAN BAGIAN CHART (BATANG & PIE) ---
st.markdown("---")
st.subheader("📊 Analisis Visual & Statistik Sistem Daur Ulang Air")

col_chart1, col_chart2 = st.columns(2)

with col_chart1:
  st.write("**Chart Batang: Perbandingan Parameter Kualitas Air**")
  # Data frame untuk chart batang parameter air
  df_batang = pd.DataFrame({
      "Parameter": ["Kekeruhan (NTU)", "Kadar O2 (%)", "pH Air", "Target pH Max"],
      "Nilai": [kekeruhan, kadar_o2, indikator_ph, 8.5],
  }).set_index("Parameter")
  st.bar_chart(df_batang)

with col_chart2:
  st.write("**Chart Pie: Proporsi Status Kesehatan Sistem Inovasi**")
  # Menggunakan Plotly untuk membuat Pie Chart yang interaktif dan rapi di Streamlit
  import plotly.express as px

  df_pie = pd.DataFrame({
      "Komponen": ["HVAC AC", "Lighting", "PAM Air", "Water Purification"],
      "Skor Kesehatan": [
          suhu_ruangan * 3,
          kesehatan_lampu,
          performa_mesin,
          kadar_o2,
      ],
  })
  fig_pie = px.pie(
      df_pie,
      names="Komponen",
      values="Skor Kesehatan",
      title="Distribusi Performa Sistem PropTech",
      hole=0.4,
  )
  st.plotly_chart(fig_pie, use_container_width=True)
