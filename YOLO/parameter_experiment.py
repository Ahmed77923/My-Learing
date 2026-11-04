import pandas as pd
import time
import cv2
from ultralytics import YOLO

# Load pretrained YOLO model
model = YOLO("yolo26n.pt")

# Open webcam
cap = cv2.VideoCapture(0)


def extract_detections(result):

    detections = []

    for box in result.boxes:

        x1, y1, x2, y2 = box.xyxy[0].tolist()

        confidence = box.conf[0].item()

        class_id = int(box.cls[0].item())

        class_name = result.names[class_id]

        detections.append({
            "class_name": class_name,
            "confidence": confidence,
            "x1": x1,
            "y1": y1,
            "x2": x2,
            "y2": y2
        })

    return pd.DataFrame(detections)


while cap.isOpened():

    ret, frame = cap.read()

    if not ret:
        break

    results = model.predict(
        source=frame,
        conf=0.25,
        iou=0.45,
        imgsz=416,
        verbose=False
    )

    result = results[0]

    # Extract predictions
    df = extract_detections(result)

    # Print first 5 detections
    print(df.head())

    # Display detections
    annotated_frame = result.plot()

    cv2.imshow("YOLO Experiment", annotated_frame)

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break


cap.release()
cv2.destroyAllWindows()




start = time.perf_counter()

results = model.predict(
    source=frame,
    conf=0.1,
    iou=0.45,
    imgsz=640,
    verbose=False
)

elapsed = time.perf_counter() - start

fps = 1 / elapsed if elapsed > 0 else 0

print(f"Inference FPS: {fps:.2f}")



try:
    while cap.isOpened():
        ret, frame = cap.read()

        if not ret:
            break

        # YOLO inference here

        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

finally:
    cap.release()
    cv2.destroyAllWindows()
    
    
    
    
