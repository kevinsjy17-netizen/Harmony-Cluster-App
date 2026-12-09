import json
import os

DATA_FILE = "cluster_data.json"

def load_data():
  """Memuat data awal atau dari file JSON lokal."""
  if os.path.exists(DATA_FILE):
    try:
      with open(DATA_FILE, "r") as f:
        return json.load(f)
    except:
      pass

  return [
      {
         "id": 1,
         "cluster": "Cluster A",
         "unit": "Unit 01",
         "air_m3": 45,
         "listrik_kwh": 320,
         "suhu_ac": 24.4,
         "kekeruhan_air": 4,
         "status": "Normal",
      },
      {
         "id": 2,
         "cluster": "Cluster A",
         "unit": "Unit 02",
         "air_m3": 65,
         "listrik_kwh": 410,
         "suhu_ac": 26.5,
         "kekeruhan_air": 6,
         "status": "Normal",
      },
      {
         "id": 3,
         "cluster": "Cluster A",
         "unit": "Unit 03",
         "air_m3": 30,
         "listrik_kwh": 280,
         "suhu_ac": 23.0,
         "kekeruhan_air": 3,
         "status": "Normal",
      },
      {
         "id": 4,
         "cluster": "Cluster B",
         "unit": "Unit 04",
         "air_m3": 55,
         "listrik_kwh": 390,
         "suhu_ac": 25.0,
         "kekeruhan_air": 2,
         "status": "Normal",
      },
      { 
         "id": 5,
         "cluster": "Cluster B",
         "unit": "Unit 05",
         "air_m3": 80,
         "listrik_kwh": 520,
         "suhu_ac": 27.2,
         "kekeruhan_air": 7,
         "status": "Normal",
      },
      {
         "id": 6,
         "cluster": "Cluster B",
         "unit": "Unit 06",
         "air_m3": 40, 
         "listrik_kwh": 310,
         "suhu_ac": 24.0,
         "kekeruhan_air": 4,
         "status": "Normal",
      },
      {
         "id": 7,
         "cluster": "Cluster B",
         "unit": "Unit 07",
         "air_m3": 50,
         "listrik_kwh": 350,
         "suhu_ac": 24.5,
         "kekeruhan_air": 5,
         "status": "Normal",
      },
      {
         "id": 8,
         "cluster": "CLuster C",
         "unit": "Unit 08",
         "air_m3": 72,
         "listrik_kwh": 480,
         "suhu_ac": 26.0,
         "kekeruhan_air": 6,
         "status": "Normal",
      },
      {
         "id": 9,
         "cluster": "Cluster C",
         "unit": "Unit 09",
         "air_m3": 35,
         "listrik_kwh": 290,
         "suhu_ac": 22.5,
         "kekeruhan_air": 3,
         "status": "Normal",
      }, 
      { 
         "id": 10,
         "cluster": "Cluster A",
         "unit": "Unit 10",
         "air_m3": 60,
         "listrik_kwh": 430,
         "suhu_ac": 25.5, 
         "kekeruhan_air": 4,
         "status": "Normal",
      },
 ]

def save_data(data):
  """Menyimpan data ke file JSON lokal."""
  with open(DATA_FILE, "w") as f:
    json.dump(data, f, indent=4)


def hitung_predictive_maintenance(suhu_ac, kekeruhan_air, listrik_kwh):
  """Logika utama: analisis skor & rekomendasi perawatan preventif."""
  pesan = []
  status_kesehatan = "Optimal"

def hitung_predctive_maintenance(
    suhu_ac, kekeruhan_air, listrik_kwh, tekanan_freon=227.7
):
  """Logika utama: analisis skor & rekomendasi perawatan preventif."""
  pesan = []
  status_kesehatan = "Optimal"

  if suhu_ac > 26.0:
    pesan.append(
        "HVAC: Suhu tinggi, risiko kerusakan kompresor dalam 5 hari ke depan."
    )
    status_kesehatan = "Warning"
  if kekeruhan_air > 5:
    pesan.append(
        "Water Filter: Kekeruhan > 5 NTU, wajib backwash membran RO segera."
    )
    status_kesehatan = "Danger"
  if listrik_kwh > 450:
    pesan.append(
        "Listrik: Konsumsi daya berlebih (boros), cek instalasi inverter."
    )
    if status_kesehatan != "Danger":
      status_kesehatan = "Warning"
  if tekanan_freon < 120:
    pesan.append(
        "HVAC: Tekanan freon rendah (< 120 PSI), cek potensi kebocoran."
    )
    if status_kesehatan != "Danger":
      status_kesehatan = "Warning"

  if not pesan:
    pesan.append(
        "Semua sistem utilitas kluster berjalan sangat baik & efisien."
    )

  return status_kesehatan, pesan

def filter_data_unit(data, keyword):
  """Pencarian/filter data (case-insensitive) sesuai standar CRUD."""
  if not keyword:
    return data
  keyword = keyword.lower()
  return [
      item
      for item in data
      if keyword in item["unit"].lower() or keyword in item["cluster"].lower()
  ]
