## Sumarrecon Flamingo Springs Command Center

# Aplikasi berbasis web PropTech untuk memantau penggunaan listrik air serta pemeliharaan prediktif

## Masalah: Aplikasi ini dibuat untuk pengelola serta penghuni yang mengalami kesulitan dalam memantau penggunaan listrik & air secara berkala hingga dapat mendeteksi tanda kerusakan pada alat rumah tangga secara dini sebelum kerusakan semakin lebih parah.

## Dengan adanya command center ini maka pengelola hingga penghuni cluster rumah dapat menghitung efisiensi biaya ultilitas dengan lebih mudah, budaya ramah lingkungan, memantau status kesehatan perangkat secara real time hingga mencatat data setiap unit secara real time.

# Fitur Unggulan
# A. Home Energy & Water Usage Cost Estimation.
# B. Predictive Maintainance & Performance Monitor.
# C. Usage Analytics & data json logs.

# Struktur
# app.py antarnmuka aplikasi
# logic.py backend engine
# cluster_data_json database lokal yang menyimpan data ultilitas
# requirements.txt pustaka python untuk deploy streamlit, pandas, altair.
# README.md dokumentasi proyek

# Cara kerja
# Pastikan aplikasi python sudah terinstall.
# Panggil seluruh dependensi yang diperlukan: ''' bash
pip install -r requirements.txt

# Log AI

# 24-11-26
# Brainstorming ide serta mencari masalah sehari hari yang membuat warga mengeluh soal tagihan listrik air serta membuat program solusinya.
# 27-11-26
# Pembuatan markup server streamlit.
# 28-11-26
# Pengerjaan program aplikasi kalkulator tagihan listrik serta air dari segi memasukan variabel awal, ruang pemrosesan dengan operator aritmatika serta pegambilan keputusan if else yang dibantu dengan gemini AI serta melakukan proses debugging kode hingga pengujian prototipe awal aplikasi.
# 2-12-26
# Penambahan tabel chart buat perhitungan tagihan ultilitas serta debugging akhir di python hingga penyimpanan hasil kodingan di GitHub.
# 5-12-26
# Pembuatan fitur predictive maintainance berbasis AI yang disertai dengan analytics chart yang dapat memantau status kesehatan serta performa peralatan ultilitas serta alat rumah tangga.
# 6-12-26
# Penyempurnaan fitur, sentuhan akhir hingga debugging code dengan menggunakan Gemini AI hingga pengujian aplikasi agar dapat berfungsi dengan maksimal. Disaat yang bersamaan pembuatan file logic.py sebagai backend engine agar saat aplikasi digunakan kinerja nya biar bagus serta penyempurnaan requirements.txt agar bisa diekspor ke streamlit lebih lancar.
# 7-12-26
# Pembuatan laporan log AI dalam readme.md.

## Perancangan 
Bantuan AI: Membantu merancang pemisahan kode antara tampilan dengan logika pemrosesan serta menyusun struktur data awal untuk 10 unit hunian.
kontribusi mandiri: menyesuaikan parameter sensor dan atribut hunian (suhu ruangan, kekeruhan, penamaan cluster) agar sesuai dengan studi kasus The Flamingo Springs Smart Home

## State Management
Bantuan AI: Memberikan solusi penggunaan st.session_state mencegah log data tereset saat halaman sedang disegarkan.
kontribusi mandiri: Mengintegrasikan mekanisme penyimpanan ke dalam kalkulasi listrik-air.

## Persiapan
Bantuan: Membantu memverifikasi struktur direktori root respiratory github serta penulisan requirements.txt hingga konfigurasi main file path saat deploy.
Kontribusi: Melakukan commit push langsung ke respiratory hingga usability testing aplikasi secara langsung di streamlit.
