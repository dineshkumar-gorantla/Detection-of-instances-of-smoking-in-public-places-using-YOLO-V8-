from ultralytics import YOLO

if __name__ == "__main__":
    model = YOLO('yolov8n.pt')  # Pre-trained YOLOv8 model
    model.train(data='data/dataset.yaml', epochs=50, imgsz=640)