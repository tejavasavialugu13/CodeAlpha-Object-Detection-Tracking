# AI Object Detection and Tracking

## Project Overview

AI Object Detection and Tracking is a real-time computer vision application developed using Python, OpenCV, and YOLO11n.

The application captures live video from a webcam, detects objects using a pre-trained YOLO model, and tracks detected objects across video frames using the ByteTrack tracking algorithm.

## Features

- Real-time webcam video input.
- Object detection using YOLO11n.
- Bounding boxes around detected objects.
- Object labels and confidence scores.
- Object tracking using ByteTrack.
- Unique tracking IDs for detected objects.
- Live video display using OpenCV.

## Technologies Used

- Python
- OpenCV
- Ultralytics YOLO11n
- PyTorch
- ByteTrack

## Project Structure

```text
CodeAlpha_Object_Detection_Tracking/
│
├── object_detection.py
├── README.md
├── .venv/
└── yolo11n.pt
```

*Note: The YOLO model file is downloaded automatically when the application runs for the first time.*

## Installation

1. Clone or download this project.
2. Open the project folder in VS Code.
3. Create a virtual environment:

```bash
python3 -m venv .venv
```

4. Activate the environment:

```bash
source .venv/bin/activate
```

5. Install the required library:

```bash
pip install ultralytics
```

## How to Run

Execute the following command:

```bash
python object_detection.py
```

The webcam will open and begin detecting and tracking objects in real time.

Press **Q** to stop the application.

## Camera Permission

On macOS, allow camera access for the application running Python under:

System Settings → Privacy & Security → Camera.

## Object Detection and Tracking Workflow

1. Capture video frames using OpenCV.
2. Pass each frame to the YOLO11n model.
3. Detect objects in the frame.
4. Track detected objects using ByteTrack.
5. Draw bounding boxes, labels and tracking IDs.
6. Display the processed video in real time.

## Conclusion

This project demonstrates the practical application of computer vision and deep learning