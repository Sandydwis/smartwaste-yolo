from collections import Counter
from pathlib import Path

import cv2
import gradio as gr
from ultralytics import YOLO


MODEL_PATH = Path("models/best.pt")

if not MODEL_PATH.exists():
    raise FileNotFoundError(
        "Model models/best.pt tidak ditemukan. "
        "Jalankan aplikasi dari folder utama repository."
    )

model = YOLO(str(MODEL_PATH))

BIN_RECOMMENDATIONS = {
    "can": "Tempat sampah logam",
    "cardboard": "Tempat sampah kertas/kardus",
    "paper": "Tempat sampah kertas/kardus",
    "plastic bottle": "Tempat sampah plastik",
}


def detect_waste(image, confidence):
    if image is None:
        return None, "Silakan masukkan gambar terlebih dahulu."

    predictions = model.predict(
        source=image,
        conf=confidence,
        imgsz=640,
        verbose=False,
    )

    result = predictions[0]

    annotated_bgr = result.plot()
    annotated_rgb = cv2.cvtColor(
        annotated_bgr,
        cv2.COLOR_BGR2RGB,
    )

    if result.boxes is None or len(result.boxes) == 0:
        return (
            annotated_rgb,
            "Tidak ada sampah target yang terdeteksi.",
        )

    class_ids = result.boxes.cls.int().cpu().tolist()

    labels = [
        model.names[class_id]
        for class_id in class_ids
    ]

    counts = Counter(labels)

    summary = [
        "HASIL DETEKSI",
        "",
    ]

    for class_name, total in counts.items():
        recommendation = BIN_RECOMMENDATIONS.get(
            class_name,
            "Periksa kategori secara manual",
        )

        summary.append(
            f"{class_name}: {total} objek"
        )

        summary.append(
            f"Rekomendasi: {recommendation}"
        )

        summary.append("")

    return annotated_rgb, "\n".join(summary)


app = gr.Interface(
    fn=detect_waste,
    inputs=[
        gr.Image(
            sources=["upload", "webcam"],
            type="numpy",
            label="Upload atau ambil foto sampah",
        ),
        gr.Slider(
            minimum=0.05,
            maximum=0.90,
            value=0.25,
            step=0.05,
            label="Confidence threshold",
        ),
    ],
    outputs=[
        gr.Image(
            label="Hasil Deteksi YOLO",
        ),
        gr.Textbox(
            label="Jumlah dan Rekomendasi Pemilahan",
            lines=12,
        ),
    ],
    title="SmartWaste-YOLO",
    description=(
        "Sistem deteksi botol plastik, kaleng, "
        "kardus, dan kertas menggunakan YOLO26."
    ),
)


if __name__ == "__main__":
    app.launch()
