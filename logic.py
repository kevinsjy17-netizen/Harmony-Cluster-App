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
         "id":
         "unit":
         "air_m3":
         "listrik_kwh":
         "suhu_ac":
         "kekeruhan_air":
         "taste":
         "status": "Normal",
      },
      {
         "id":
         "unit":
         "air_m3":
         "listrik_kwh":
         "suhu_ac":
         "kekeruhan_air":
         "taste":
         "status": "Normal",
      },
      {
         "id":
         "unit":
         "air_m3":
         "listrik_kwh":
         "suhu_ac":
         "kekeruhan_air":
         "taste":
         "status": "Normal",
      },
      {
         "id":
         "unit":
         "air_m3":
         "listrik_kwh":
         "suhu_ac":
         "kekeruhan_air":
         "taste":
         "status": "Normal",
      },
      { 
         "id":
         "unit":
         "air_m3":
         "listrik_kwh":
         "suhu_ac":
         "kekeruhan_air":
         "taste":
         "status": "Normal",
      },
      {
         "id":
         "unit":
         "air_m3":
         "listrik_kwh":
         "suhu_ac":
         "kekeruhan_air":
         "taste":
         "status": "Normal",
      },
      {
         "id":
         "unit":
         "air_m3":
         "listrik_kwh":
         "suhu_ac":
         "kekeruhan_air":
         "taste":
         "status": "Normal",
      },
      {
         "id":
         "unit":
         "air_m3":
         "listrik_kwh":
         "suhu_ac":
         "kekeruhan_air":
         "taste":
         "status": "Normal",
      },
      {
         "id":
         "unit":
         "air_m3":
         "listrik_kwh":
         "suhu_ac":
         "kekeruhan_air":
         "taste":
         "status": "Normal",
      }, 
      { 
         "id":
         "unit":
         "air_m3":
         "listrik_kwh":
         "suhu_ac":
         "kekeruhan_air":
         "taste":
         "status": "Normal",
      },
 ]

def save_data(data):
  """Menyimpan data ke file JSON lokal."""
  with open(DATA_FILE, "w") as f:
    json.dump(data, f, indent=4)


def hitung_predctive_maintenance(suhu_ac, kekeruhan_air, listrik_kwh):
  """Logika utama: analisis skor & rekomendasi perawatan preventif."""
  pesan = []
  status_kesehatan = "Optimal"
