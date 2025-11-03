import cv2
import time
from datetime import datetime
from ultralytics import YOLO

model = YOLO('yolov8n.pt')

def get_density_label(count):
    if count > 15:
        return "High"
    elif 6 <= count <= 15:
        return "Medium"
    else:
        return "Low"

cap = cv2.VideoCapture(0)

last_update_time = time.time()
update_interval = 10  # seconds

person_count = 0
density = "Calculating..."

while True:
    ret, frame = cap.read()
    if not ret:
        break

    current_time = time.time()

    if current_time - last_update_time >= update_interval:
        results = model.predict(frame, verbose=False)  

        for r in results:
            for box in r.boxes:
                if int(box.cls[0]) == 0:  
                    count += 1

        person_count = count
        density = get_density_label(person_count)

        
        now = datetime.now().strftime("%H:%M:%S")
        print(f"Time: {now} | People Count: {person_count} | Density: {density}")

        last_update_time = current_time


    results = model.predict(frame, stream=True, verbose=False)
    for r in results:
        for box in r.boxes:
            if int(box.cls[0]) == 0:
                x1, y1, x2, y2 = map(int, box.xyxy[0])
                cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 255, 0), 2)


    cv2.putText(frame, f'People Count: {person_count}', (10, 30),
                cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 0, 0), 2)
    cv2.putText(frame, f'Density: {density}', (10, 70),
                cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)

    cv2.imshow("Bus Crowd Density Detection", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
