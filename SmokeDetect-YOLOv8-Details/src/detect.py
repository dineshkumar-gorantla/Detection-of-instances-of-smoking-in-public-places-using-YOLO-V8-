from ultralytics import YOLO
import sys

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python detect.py --source path_to_image_or_video")
        sys.exit(1)
    
    source = sys.argv[2]
    model = YOLO('runs/detect/train/weights/best.pt')
    results = model.predict(source=source, save=True)
    print("Detection completed. Results saved in runs/detect.")