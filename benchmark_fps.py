import cv2
import time
import csv
import platform
from pathlib import Path
from ultralytics import YOLO

BASE_DIR = Path(__file__).resolve().parent
IMAGE_DIR = BASE_DIR / 'images'

image_paths = sorted([
    p for p in IMAGE_DIR.iterdir()
    if p.suffix.lower() in ['.jpg', '.jpeg', '.png']
])

images = []

for path in image_paths:
    img = cv2.imread(str(path))
    if img is not None:
        images.append(img)

assert len(images) == 75, "Jumlah gambar harus 75"

print("Processor:", platform.processor())
print("Jumlah gambar:", len(images))
print("Device: CPU")

model_paths = {
    'YOLOv8n': BASE_DIR / 'YOLOv8n_best.pt',
    'YOLOv8s': BASE_DIR / 'YOLOv8s_best.pt'
}

results = []

for name, model_path in model_paths.items():

    print(f"\nPengujian {name}")
    model = YOLO(str(model_path))

    # Warm-up
    for img in images[:5]:
        model.predict(
            img,
            imgsz=640,
            conf=0.25,
            iou=0.7,
            rect=False,
            device='cpu',
            verbose=False
        )

    # Pengukuran kecepatan
    times = []

    for i, img in enumerate(images, start=1):

        start = time.perf_counter()

        model.predict(
            img,
            imgsz=640,
            conf=0.25,
            iou=0.7,
            rect=False,
            device='cpu',
            verbose=False
        )

        times.append(time.perf_counter() - start)

        if i % 25 == 0:
            print(f"Progress: {i}/{len(images)}")

    total_time = sum(times)
    latency = total_time / len(images) * 1000
    fps = len(images) / total_time

    print(f"Total waktu : {total_time:.2f} detik")
    print(f"Latency     : {latency:.2f} ms")
    print(f"FPS         : {fps:.2f}")

    results.append([
        name,
        len(images),
        round(total_time, 4),
        round(latency, 4),
        round(fps, 4)
    ])

# Penyimpanan hasil pengujian
with open(BASE_DIR / 'Hasil_Benchmark.csv',
          'w', newline='') as f:

    writer = csv.writer(f)

    writer.writerow([
        'Model',
        'Jumlah Gambar',
        'Total Waktu (s)',
        'Latency (ms)',
        'FPS'
    ])

    writer.writerows(results)

print("\nPengujian selesai.")
print("Hasil tersimpan pada Hasil_Benchmark.csv")