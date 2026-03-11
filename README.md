# Real-Time-Face-Recognition-for-Crime-Monitoring

## Overview
This project is a **real-time crime monitoring system** built using **Python and OpenCV**.
The system uses a webcam to detect faces and compare them with a stored **criminal database**.
If a match is found, the system triggers an **alarm alert**, captures a **snapshot**, and records the incident in a **crime log file**.

The goal of this project is to demonstrate how **computer vision and artificial intelligence** can be used for **automated surveillance and crime detection**.
---

## Features
* Real-time **face detection using OpenCV**
* **Criminal face recognition** using LBPH algorithm
* **Alarm alert system** when a criminal is detected
* **Automatic snapshot capture** as evidence
* **Crime logging system** to store detection history
* Displays **Unknown** label for faces not in database
* Runs using a **webcam for live surveillance**
---

## Technologies Used
* Python
* OpenCV
* NumPy
* LBPH Face Recognizer
* Haar Cascade Face Detection
---

## Project Structure
crime-detection-system
│
├── main.py
├── detector.py
├── alarm.mp3
│
├── criminals
│   └── criminal1.jpg
│
├── snapshots
│
└── crime_log.txt
---

## How It Works
1. The system starts the webcam for live monitoring.
2. Faces are detected using **Haar Cascade Classifier**.
3. Detected faces are compared with images stored in the **criminal database**.
4. If a match is found:
   * Alarm sound is triggered
   * Snapshot is captured
   * Incident is logged with date and time
5. If no match is found, the face is labeled as **Unknown**.
---

## How to Run the Project
### 1. Install Dependencies
pip install opencv-contrib-python numpy playsound
```
### 2. Add Criminal Images
Place criminal face images inside the **criminals** folder.

### 3. Run the Program
python main.py
```
Press **Q** to exit the camera.
---

## Example Output
* Face detected on camera
* Criminal name displayed on screen
* Alarm sound triggered
* Snapshot saved in `snapshots/`
* Detection recorded in `crime_log.txt`
---

## Applications
* Smart CCTV surveillance systems
* Public security monitoring
* Restricted area access control
* Automated criminal identification
---

## Future Improvements
* Weapon detection using YOLO
* Email alert system
* Web dashboard for crime logs
* Multi-camera surveillance support
* Cloud database for criminal records
---
Developed as a **Computer Vision project using Python and OpenCV**.
