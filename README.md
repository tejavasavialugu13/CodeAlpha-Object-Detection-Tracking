# AI Object Detection and Tracking using YOLO11 and Deep SORT

## Project Overview
This project is developed as part of the CodeAlpha Artificial Intelligence Internship (Task 4).

It is a real-time AI-based object detection and tracking system that uses the YOLO11n pre-trained model for object detection and the Deep SORT algorithm for object tracking.

The system captures live video through a webcam, detects multiple objects, assigns unique tracking IDs, and displays bounding boxes around detected objects.

## Features
- Real-time object detection using a webcam.
- Object detection using the YOLO11n pre-trained model.
- Object tracking using Deep SORT.
- Bounding boxes around detected objects.
- Displays object names and unique tracking IDs.
- Live video processing using OpenCV.
- Easy-to-use implementation.

## Technologies Used
- **Python** – Programming language.
- **OpenCV** – Webcam access and image processing.
- **YOLO11n** – Pre-trained object detection model.
- **Deep SORT** – Object tracking algorithm.
- **PyTorch** – Deep learning framework.
- **Ultralytics** – YOLO model implementation.

## Project Structure

```text
CodeAlpha_Object_Detection_Tracking/
│
├── object_detection.py
├── requirements.txt
├── README.md
├── .gitignore
└── yolo11n.pt  (downloaded automatically when required)
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/tejavasavialugu13/CodeAlpha-Object-Detection-Tracking.git
```

### 2. Navigate to the Project Folder

```bash
cd CodeAlpha-Object-Detection-Tracking
```

### 3. Create a Virtual Environment

```bash
python3 -m venv .venv
```

### 4. Activate the Virtual Environment

For macOS and Linux:

```bash
source .venv/bin/activate
```

### 5. Install Required Libraries

```bash
pip install -r requirements.txt
pip install "setuptools<81"
```

### 6. Run the Project

```bash
python object_detection.py
```

The YOLO11n model weights are downloaded automatically by Ultralytics if they are not already available locally.

## How It Works

1. The webcam captures live video using OpenCV.
2. YOLO11n processes each video frame and detects objects.
3. The detected object coordinates, confidence scores, and class labels are passed to Deep SORT.
4. Deep SORT tracks objects across frames and assigns unique tracking IDs.
5. OpenCV displays bounding boxes, object labels, and tracking IDs in real time.
6. Press **Q** to stop the detection and close the webcam window.

## Output

The application displays a live webcam window with:
- Detected object names.
- Green bounding boxes.
- Unique tracking IDs for tracked objects.

## Requirements

- Python 3
- Webcam
- Internet connection for initial model download
- Required Python libraries listed in `requirements.txt`

**Note for macOS users:** Allow camera access to Terminal or VS Code under System Settings → Privacy & Security → Camera.

## Conclusion

This project demonstrates real-time object detection and tracking using YOLO11n, OpenCV, and Deep SORT. It provides practical experience in computer vision, deep learning, and object tracking.

## Internship Details

**Organization:** CodeAlpha  
**Domain:** Artificial Intelligence  
**Task:** Task 4 – Object Detection and Tracking

**GitHub Repository:**  
https://github.com/tejavasavialugu13/CodeAlpha-Object-Detection-Tracking