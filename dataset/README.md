# Dataset Deteksi Masker

Dataset kustom berisi 500 citra beranotasi YOLO untuk dua kelas:

| ID | Kelas | Deskripsi |
|---:|---|---|
| 0 | with_mask | Wajah menggunakan masker |
| 1 | without_mask | Wajah tanpa masker |

## Komposisi citra

| Sumber | with_mask | without_mask | Total |
|---|---:|---:|---:|
| Primer (foto langsung) | 75 | 75 | 150 |
| Sekunder (Roboflow Universe) | 175 | 175 | 350 |
| Total | 250 | 250 | 500 |

Data primer diambil dengan variasi wajah menghadap lurus, ke kiri, ke kanan, dan jarak lebih jauh. Anotasi primer dilakukan manual dengan bounding box wajah pada Roboflow. Data sekunder dipilih dari sumber publik dan diselaraskan labelnya.

| Subset | Primer | Sekunder | Total |
|---|---:|---:|---:|
| Training | 150 | 200 | 350 |
| Validation | 0 | 75 | 75 |
| Testing | 0 | 75 | 75 |

Terdapat 687 objek beranotasi, yaitu 381 with_mask dan 306 without_mask. Jumlah objek tidak sama dengan jumlah citra karena satu citra dapat memuat lebih dari satu wajah.

## Preprocessing

- Auto-Orient
- Resize Fit Within 640 × 640 pada Roboflow
- Tidak ada penambahan citra melalui augmentasi Roboflow; augmentasi bawaan diterapkan saat training.

## Sumber dan lisensi

Dataset sekunder: Roboflow Universe Projects, **Mask Wearing**, versi 1 (raw-images), 2022.

https://universe.roboflow.com/roboflow-universe-projects/mask-wearing-iskms/dataset/1

Lisensi sumber sekunder: Creative Commons Attribution 4.0 International (CC BY 4.0). README ekspor gabungan mencantumkan Platform Dataset License 1.0. Atribusi sumber sekunder tetap dipertahankan.

Data primer tidak dipublikasikan tanpa persetujuan tambahan dari subjek. Akses dataset lengkap untuk kepentingan penilaian perlu diberikan melalui penyimpanan terbatas sesuai izin yang telah diperoleh. Tidak ada gambar sintetis Gemini dalam dataset akhir.
