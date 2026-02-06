from ultralytics import YOLO

# Load YOLOv8 nano model
model = YOLO("yolov8n.pt")

# Train on helmet dataset
model.train(
    data="dataset/data.yaml",
    epochs=20,
    imgsz=640,
    batch=8
)

print("Training completed. Best model saved in runs/detect/train/weights/best.pt")
