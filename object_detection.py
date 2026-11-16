
import cv2
from ultralytics import YOLO
from deep_sort_realtime.deepsort_tracker import DeepSort

# Load YOLO11 model
model = YOLO("yolo11n.pt")

# Initialize Deep SORT tracker
tracker = DeepSort(max_age=30)

# Open MacBook webcam
cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("Error: Could not access webcam.")
    exit()

print("Webcam started!")
print("YOLO11 + Deep SORT is running.")
print("Press Q to stop detection.")

while True:
    success, frame = cap.read()

    if not success:
        print("Could not read webcam frame.")
        break

    # Detect objects using YOLO
    results = model(frame, conf=0.35, verbose=False)

    detections = []

    # Prepare detections for Deep SORT
    for result in results:
        for box in result.boxes:
            x1, y1, x2, y2 = map(int, box.xyxy[0])
            confidence = float(box.conf[0])
            class_id = int(box.cls[0])
            label = model.names[class_id]

            width = x2 - x1
            height = y2 - y1

            detections.append(
                ([x1, y1, width, height], confidence, label)
            )

    # Track objects using Deep SORT
    tracks = tracker.update_tracks(detections, frame=frame)

    # Draw bounding boxes and tracking IDs
    for track in tracks:
        if not track.is_confirmed():
            continue

        track_id = track.track_id
        left, top, right, bottom = map(int, track.to_ltrb())

        cv2.rectangle(
            frame,
            (left, top),
            (right, bottom),
            (0, 255, 0),
            2
        )

        class_name = track.get_det_class()
        text = f"{class_name} ID: {track_id}"

        cv2.putText(
            frame,
            text,
            (left, max(top - 10, 20)),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.6,
            (0, 255, 0),
            2
        )

    # Display output
    cv2.imshow("YOLO11 + Deep SORT Object Tracking", frame)

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

# Release resources
cap.release()
cv2.destroyAllWindows()

print("Object detection and tracking stopped.")
