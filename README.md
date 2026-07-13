# SmartWaste-YOLO

SmartWaste-YOLO adalah sistem computer vision untuk mendeteksi,
menghitung, dan memberikan rekomendasi pemilahan sampah menggunakan
Ultralytics YOLO26.

## Identitas

- Nama: Sandy Dwi Setianto
- NIM: 2305101093
- Program Studi: Teknik Informatika
- Mata Kuliah: Multimedia Cerdas
- Dosen Pengampu: Moch Yusuf Asyhari, S.Tr.Kom., M.Kom.

## Permasalahan

Pemilahan sampah masih sering dilakukan secara manual. Botol plastik,
kaleng, kardus, dan kertas dapat tercampur sehingga menghambat proses
pengumpulan dan daur ulang.

## Solusi

Proyek ini membangun model object detection berbasis YOLO26 untuk
mendeteksi lokasi dan jenis sampah dalam gambar.

Sistem menampilkan:

- bounding box;
- label kelas;
- confidence score;
- jumlah objek;
- rekomendasi tempat pemilahan.

## Kelas yang Dideteksi

1. `can`
2. `cardboard`
3. `paper`
4. `plastic bottle`

## Fitur

- Upload gambar
- Input webcam
- Deteksi beberapa objek sekaligus
- Bounding box dan confidence score
- Penghitungan jumlah objek
- Rekomendasi pemilahan sampah
- Antarmuka berbasis Gradio

## Cara Kerja

text
Gambar atau Webcam
        ↓
Preprocessing Gambar
        ↓
Model YOLO26
        ↓
Deteksi Bounding Box dan Kelas
        ↓
Penghitungan Objek
        ↓
Rekomendasi Pemilahan

