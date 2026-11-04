import pandas as pd

import cv2
from ultralytics import YOLO

# Load pretrained model
model = YOLO("yolo11n.pt")

# Open webcam
cap = cv2.VideoCapture(0)

while cap.isOpened():

    ret, frame = cap.read()

    if not ret:
        break

    # Run inference
    results = model.predict(
        source=frame,
        conf=0.25,
        imgsz=640,
        verbose=False
    )

    # Get first result
    result = results[0]

    # Extract detections
    boxes = result.boxes

    for box in boxes:

        # Bounding Box coordinates
        x1, y1, x2, y2 = box.xyxy[0].tolist()

        # Confidence score
        confidence = box.conf[0].item()

        # Class ID
        class_id = int(box.cls[0].item())

        # Class name
        class_name = model.names[class_id]

        print(
            f"Class: {class_name}, "
            f"Confidence: {confidence:.2f}, "
            f"Box: {[x1, y1, x2, y2]}"
        )

    # Display annotated frame
    annotated_frame = result.plot()

    cv2.imshow("YOLO Detection", annotated_frame)

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()





detections = []

for box in result.boxes:

    x1, y1, x2, y2 = box.xyxy[0].tolist()

    confidence = float(box.conf[0])

    class_id = int(box.cls[0])

    class_name = result.names[class_id]

    detection = {
        "class_id": class_id,
        "class_name": class_name,
        "confidence": confidence,
        "x1": x1,
        "y1": y1,
        "x2": x2,
        "y2": y2
    }

    detections.append(detection)

df = pd.DataFrame(detections)
print(df)