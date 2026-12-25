# Deteksi Penggunaan Masker Secara Realtime Menggunakan YOLOv8

Proyek akhir UAS Pembelajaran Mesin Lanjut (ECS60233), Program Studi Teknik Komputer, Fakultas Teknologi Informasi, Universitas Andalas, 2026.

## Anggota kelompok

- Adinda Dewi Erlianna Pasaribu (2311511014)
- Bima Setia Pratama (2311512018)
- Rintan Amorade (2311513044)

## Deskripsi

Sistem mendeteksi wajah dengan dua kelas: `with_mask` (pakai masker) dan `without_mask` (tanpa masker). Dua varian YOLOv8 dibandingkan melalui transfer learning, evaluasi pada data yang terpisah, dan benchmark inferensi CPU. Model YOLOv8n dipilih untuk implementasi realtime menggunakan OpenCV dan webcam laptop.

## Dataset

Dataset terdiri atas 500 citra beranotasi bounding box: 150 citra primer (30%) dan 350 citra sekunder (70%). Pembagian data adalah 350 training, 75 validation, dan 75 testing. Seluruh data primer ditempatkan pada subset training. Rincian sumber, kelas, serta lisensi dicantumkan di [dataset/README.md](dataset/README.md).

## Konfigurasi training

| Parameter | Nilai |
|---|---|
| Model | YOLOv8n dan YOLOv8s |
| Epoch | 50 |
| Ukuran input | 640 × 640 |
| Batch size | 16 |
| Optimizer | AdamW |
| Learning rate awal | 0,001 |
| Seed | 42 |
| Early stopping | Dinonaktifkan (patience=0) |
| Perangkat training | NVIDIA Tesla T4 (Google Colab) |

## Hasil

| Metrik | YOLOv8n | YOLOv8s |
|---|---:|---:|
| Test precision | 83,50% | 84,17% |
| Test recall | 78,64% | 78,45% |
| Test mAP@50 | 84,45% | 78,06% |
| Test mAP@50–95 | 46,13% | 40,53% |
| Benchmark FPS CPU | 34,96 | 17,64 |
| Latency CPU per citra | 28,61 ms | 56,71 ms |

Benchmark menggunakan 75 citra validation pada laptop Intel Core i7-13700HX dengan RAM 16 GB. Pengujian webcam pada tujuh skenario mencakup jarak, pencahayaan, dan sudut wajah. Rata-rata FPS dari 14 cuplikan pengujian adalah 17,06; angka ini merupakan rata-rata pembacaan screenshot, bukan rata-rata seluruh sesi. Sistem memiliki keterbatasan pada pencahayaan redup dan belum divalidasi pada populasi yang luas.

## Struktur proyek

```text
Face_Mask_Detection_YOLOv8/
├── UAS_PML_BIMA_DINDA_RINTAN.ipynb
├── realtime_mask.py
├── benchmark_fps.py
├── README.md
├── requirements.txt
├── .gitignore
├── models/
│   ├── YOLOv8n_best.pt
│   └── YOLOv8s_best.pt
├── dataset/
│   └── README.md
└── results/
    ├── YOLOv8n_Baseline/
    ├── YOLOv8s_Alternatif_Final/
    └── Hasil_Benchmark.csv
```

## Menjalankan sistem pada Windows

Buka CMD pada folder proyek. Jika belum memiliki virtual environment, jalankan:

```bat
py -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements.txt
```

Pastikan bobot model tersedia pada `models/`. Script lokal sebelumnya dapat menggunakan bobot di folder kerja; sesuaikan path bobot di dalam `realtime_mask.py` dan `benchmark_fps.py` dengan lokasi saat ini. Contoh path relatif: `models/YOLOv8n_best.pt` dan `models/YOLOv8s_best.pt`.

Untuk menjalankan webcam:

```bat
.venv\Scripts\python.exe realtime_mask.py
```

Tekan Q untuk menutup jendela aplikasi. Untuk benchmark, siapkan kembali 75 citra validation sesuai lokasi yang dibaca oleh script, kemudian jalankan:

```bat
.venv\Scripts\python.exe benchmark_fps.py
```

## Reproduksi training

Buka notebook di Google Colab, pilih GPU, dan sesuaikan lokasi dataset ZIP dan folder hasil di Google Drive. Notebook berisi proses mulai dari persiapan dataset hingga evaluasi dan pengamatan realtime. Dataset primer dan citra evaluasi disimpan terpisah serta hanya dibagikan kepada pihak yang berwenang. Riwayat output notebook yang memuat gambar wajah perlu diperlakukan sebagai dokumentasi terbatas.

## Sumber dan penggunaan AI

- Model: [Ultralytics YOLOv8](https://docs.ultralytics.com/models/yolov8/).
- Dataset publik: [Mask Wearing, Roboflow Universe, versi 1](https://universe.roboflow.com/roboflow-universe-projects/mask-wearing-iskms/dataset/1).
- Integrasi kamera: [OpenCV](https://opencv.org/).
- ChatGPT digunakan sebagai alat bantu penyusunan dan pemeriksaan kode, pengolahan hasil, serta penyusunan laporan. Citra primer tidak dihasilkan menggunakan AI generatif.

Repositori ini ditujukan untuk dokumentasi akademik. Jangan mempublikasikan data atau dokumentasi yang memperlihatkan wajah subjek tanpa persetujuan yang sesuai.

## Kontribusi Anggota Kelompok

| Nama | Kontribusi | Persentase |
|---|---|---:|
| Adinda Dewi Erlianna Pasaribu | Akuisisi dataset, anotasi, preprocessing, pemeriksaan dataset, dan studi literatur | 33⅓% |
| Bima Setia Pratama | Pelatihan model, eksperimen YOLOv8n dan YOLOv8s, benchmark FPS, dan integrasi OpenCV | 33⅓% |
| Rintan Amorade | Evaluasi model, analisis kesalahan deteksi, pengujian realtime, dan dokumentasi hasil | 33⅓% |
| **Total** | | **100%** |

Seluruh anggota berkontribusi dalam perumusan masalah,
pembahasan hasil, penyusunan artikel jurnal, dan persiapan demo UAS.
