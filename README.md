# 🤖 AI Object Detection and Tracking using YOLO11 and Deep SORT

A real-time AI-powered object detection and tracking application built using Python, YOLO11n, OpenCV, and Deep SORT.

Developed as part of the **CodeAlpha Artificial Intelligence Internship – Task 4**.

## 🚀 Project Overview

This project detects objects through a live webcam feed and tracks them using unique tracking IDs.

YOLO11n identifies objects in each video frame, while Deep SORT tracks detected objects across frames.

## ✨ Features

- Real-time object detection using webcam
- YOLO11n pre-trained detection model
- Object tracking using Deep SORT
- Green bounding boxes around detected objects
- Unique tracking IDs
- Live video processing using OpenCV

## 📸 Project Output

The following screenshot demonstrates the application detecting a person and assigning a tracking ID.

![Object Detection Output](object-detection-preview.png)

## 🛠️ Technologies Used

- Python
- YOLO11n
- OpenCV
- Deep SORT
- PyTorch
- Ultralytics

## 📂 Project Structure

```text
CodeAlpha-Object-Detection-Tracking/
│
├── object_detection.py
├── requirements.txt
├── README.md
├── .gitignore
└── object-detection-preview.png
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/tejavasavialugu13/CodeAlpha-Object-Detection-Tracking.git
```

### 2. Navigate to the project folder

```bash
cd CodeAlpha-Object-Detection-Tracking
```

### 3. Create a virtual environment

```bash
python3 -m venv .venv
```

### 4. Activate the environment

```bash
source .venv/bin/activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
pip install "setuptools<81"
```

### 6. Run the application

```bash
python object_detection.py
```

The YOLO11n model weights are downloaded automatically by Ultralytics when required.

Press **Q** to stop the detection window.

## 🔍 How It Works

1. OpenCV captures live video through the webcam.
2. YOLO11n detects objects in each frame.
3. Detection results are passed to Deep SORT.
4. Deep SORT tracks objects and assigns unique IDs.
5. OpenCV displays bounding boxes, object labels, and tracking IDs.

## 💻 System Requirements

- Python 3
- Webcam
- Internet connection for initial model download
- Required Python libraries

**macOS users:** Allow camera access to Terminal or VS Code under System Settings → Privacy & Security → Camera.

## 🎓 Internship Details

- Organization: CodeAlpha
- Domain: Artificial Intelligence
- Task: Task 4 – Object Detection and Tracking

## 👩‍💻 Author

**Teja Vasavi**

B.Tech – Computer Science and Engineering (AI & ML)

GitHub: [@tejavasavialugu13](https://github.com/tejavasavialugu13)

---

⭐ If you find this project interesting, consider giving the repository a star!
