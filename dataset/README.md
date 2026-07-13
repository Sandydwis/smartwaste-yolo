# Dataset SmartWaste-YOLO

## Sumber Dataset

Dataset diperoleh dari Roboflow Universe.

- Nama dataset: small case classes
- Jenis proyek: Object Detection
- Format ekspor: YOLOv8 / Ultralytics YOLO
- Dataset version: smartwaste-4-classes-v1

## Kelas yang Digunakan

1. can
2. cardboard
3. paper
4. plastic bottle

## Pembagian Dataset

| Bagian | Jumlah |
|---|---:|
| Training | 1.096 gambar |
| Validation | 346 gambar |
| Testing | 142 gambar |
| Total | 1.584 gambar |

## Preprocessing

- Auto-Orient
- Resize Fit Within 640 × 640
- Modify Classes
- Menghapus 21 kelas yang tidak digunakan

## Format Anotasi

Dataset menggunakan format anotasi YOLO untuk object detection.

## Catatan

Dataset lengkap tidak dimasukkan ke GitHub karena ukurannya besar.
Dataset dapat diakses melalui Roboflow Dataset Version.

https://app.roboflow.com/sandyys-workspace/small-case-classes
