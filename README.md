# Bus Crowd Density Detection System (Real-Time)

This project uses **Computer Vision (YOLOv8)** to detect the number of people inside a bus and classify the **crowd density** into:

* **Low**
* **Medium**
* **High**

The system captures live video through a **webcam** and counts people in real time, displaying results every **10 seconds**.

---

##  Features

* Real-time crowd monitoring using webcam
* People detection using YOLOv8
* Density classification (Low, Medium, High)
* Terminal output every 10 seconds
* Live bounding boxes drawn on detected people

---

##  Technologies Used

| Component       | Technology                     |
| --------------- | ------------------------------ |
| Language        | Python                         |
| Framework       | YOLOv8 (Ultralytics)           |
| Computer Vision | OpenCV                         |
| Model           | Pretrained YOLO (COCO dataset) |

---

##  Requirements

* Python 3.7+
* Webcam
* Packages:

  ```bash
  pip install ultralytics opencv-python
  ```

---

##  Project Structure

```
Bus-buddy/
 ├── crowd_density.py
 └── README.md
```

---

##  Running the Project

Run the script:

```bash
python crowd_density.py
```

Press `Q` anytime to stop the camera.

---

##  Density Thresholds

| People Count | Crowd Density |
| ------------ | ------------- |
| 0 – 5        | Low           |
| 6 – 15       | Medium        |
| > 15         | High          |

---

##  Working Principle

1. Capture video from webcam
2. Detect people using YOLOv8
3. Count detected persons
4. Evaluate density level
5. Display visuals + print results every 10s

---

##  Output Example

### Terminal Output (Every 10 seconds)

```
Time: 10:31:22 | People Count: 8 | Density: Medium
```

### On-Screen Display

* Bounding boxes around people
* Person count in top-left
* Density label in top-left

---

##  Future Enhancements

* Push data to cloud dashboard (Firebase/ThingsBoard)
* Raspberry Pi deployment
* Bus CCTV integration

---

##  License

This project is for academic and research purposes. Feel free to modify and enhance.

---

##  Acknowledgements

* Ultralytics YOLOv8
* OpenCV Team

---

##  Author
Sanjay S
