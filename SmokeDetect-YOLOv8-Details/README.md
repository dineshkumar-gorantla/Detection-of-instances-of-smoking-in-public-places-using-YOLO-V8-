# Detection of Instances of Smoking in Public Places using YOLOv8

## 📌 Project Overview
This project uses the YOLOv8 deep learning model to detect smoking instances in public places. The system processes images or live video feeds to identify people smoking.

## 🎯 Objectives
- Detect instances of smoking in public areas.
- Enable authorities to monitor smoking-restricted zones.
- Provide real-time alerts for enforcement.
- Create a scalable and accurate model for smoking detection.

## 🛠 Tools and Technologies
- **Python 3.8+**
- **YOLOv8** (Ultralytics)
- **PyTorch**
- **OpenCV**
- **Matplotlib & NumPy**
- **LabelImg** (for dataset annotation)

## 📂 Dataset
You need a dataset of images showing people smoking and not smoking in public areas.
1. Collect images from open datasets or public sources.
2. Annotate using **LabelImg** or **makesense.ai**.
3. Labels should be in YOLO format.

**Dataset YAML Example:**
```yaml
path: ../data
train: images/train
val: images/val
nc: 1
names: ['smoking']
```

## ▶ How to Run

### 1️⃣ Install Dependencies
```bash
pip install -r requirements.txt
```

### 2️⃣ Prepare Dataset
- Place training images in `data/images/train`.
- Place validation images in `data/images/val`.
- Place YOLO-format labels in `data/labels/train` and `data/labels/val`.

### 3️⃣ Train the Model
```bash
python src/train.py
```

### 4️⃣ Run Detection
```bash
python src/detect.py --source path_to_image_or_video
```

### 5️⃣ View Results
- Detection results will be saved in `runs/detect`.

## ⚠ Ethical Considerations
- Respect privacy rights while collecting and processing data.
- Use in compliance with local surveillance laws.

---
