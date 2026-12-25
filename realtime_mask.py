import cv2
import time
from collections import deque
from pathlib import Path
from ultralytics import YOLO

# 1. Inisialisasi model
BASE_DIR = Path(__file__).resolve().parent
model = YOLO(str(BASE_DIR / 'YOLOv8n_best.pt'))

label_indo = {
    'with_mask': 'Pakai Masker',
    'without_mask': 'Tanpa Masker'
}

# 2. Inisialisasi webcam
cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)

if not cap.isOpened():
    cap.release()
    cap = cv2.VideoCapture(0)

if not cap.isOpened():
    raise RuntimeError("Webcam tidak dapat dibuka")

cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)

frame_times = deque(maxlen=30)
total_time = 0
total_frames = 0
frame_count = 0

print("Sistem deteksi masker berjalan")
print("Tekan Q untuk keluar")

try:
    while True:

        start_time = time.perf_counter()

        # 3. Akuisisi frame
        ret, frame = cap.read()

        if not ret:
            print("Gagal membaca frame")
            break

        # 4. Inferensi YOLOv8n
        results = model.predict(
            frame,
            imgsz=640,
            conf=0.25,
            iou=0.7,
            rect=False,
            device='cpu',
            verbose=False
        )

        with_mask = 0
        without_mask = 0

        # 5. Visualisasi hasil deteksi
        for box in results[0].boxes:

            x1, y1, x2, y2 = map(
                int, box.xyxy[0].tolist()
            )

            cls = int(box.cls[0])
            conf = float(box.conf[0])
            label = model.names[cls]

            if label == 'with_mask':
                color = (0, 255, 0)
                with_mask += 1

            elif label == 'without_mask':
                color = (0, 0, 255)
                without_mask += 1

            else:
                continue

            cv2.rectangle(
                frame,
                (x1, y1),
                (x2, y2),
                color,
                2
            )

            cv2.putText(
                frame,
                f'{label_indo[label]} {conf:.2f}',
                (x1, max(y1 - 10, 20)),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.55,
                color,
                2
            )

        # 6. Menampilkan FPS dan jumlah objek
        fps = (
            len(frame_times) / sum(frame_times)
            if frame_times else 0
        )

        cv2.putText(
            frame,
            f'FPS: {fps:.1f}',
            (10, 25),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.6,
            (255, 255, 255),
            2
        )

        cv2.putText(
            frame,
            f'Pakai Masker: {with_mask}',
            (10, 50),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.6,
            (0, 255, 0),
            2
        )

        cv2.putText(
            frame,
            f'Tanpa Masker: {without_mask}',
            (10, 75),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.6,
            (0, 0, 255),
            2
        )

        cv2.imshow(
            'Deteksi Penggunaan Masker - YOLOv8n',
            frame
        )

        key = cv2.waitKey(1) & 0xFF

        # 7. Pengukuran waktu pemrosesan
        elapsed = time.perf_counter() - start_time
        frame_count += 1

        # Abaikan lima frame pertama sebagai warm-up
        if frame_count > 5:
            frame_times.append(elapsed)
            total_time += elapsed
            total_frames += 1

        if key == ord('q'):
            break

finally:

    # 8. Menghentikan sistem
    cap.release()
    cv2.destroyAllWindows()

    if total_frames > 0:

        print("\nHASIL PENGUJIAN REALTIME")
        print("------------------------")
        print(f"Jumlah frame : {total_frames}")
        print(f"FPS rata-rata: {total_frames / total_time:.2f}")
        print(f"Latency      : {total_time / total_frames * 1000:.2f} ms")