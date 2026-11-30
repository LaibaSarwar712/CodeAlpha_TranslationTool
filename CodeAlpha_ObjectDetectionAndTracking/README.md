# CodeAlpha Object Detection and Tracking

A Python application that detects common objects in images and performs multi-object tracking in videos. It uses the pretrained YOLOv8 nano model, ByteTrack, OpenCV, and Streamlit.

## Features

- Upload JPG, JPEG, PNG, and WEBP images for object detection.
- Upload MP4, AVI, MOV, and MKV videos for object detection and tracking.
- Draws bounding boxes, class labels, and confidence scores.
- Uses ByteTrack to keep object IDs consistent across video frames.
- Shows object counts and the number of unique tracked IDs.
- Download the annotated image or processed video.
- Adjustable confidence threshold.

## Project structure

```
CodeAlpha_ObjectDetectionAndTracking/
├── app.py
├── requirements.txt
└── README.md
```

## Requirements

- Python 3.10 or newer
- Internet connection on the first run to download the YOLOv8n model weights
- A computer capable of running PyTorch/Ultralytics (CPU works; a supported GPU is faster)

## Run locally

1. Clone the repository:

   ```bash
   git clone https://github.com/LaibaSarwar712/CodeAlpha_TranslationTool.git
   cd CodeAlpha_TranslationTool/CodeAlpha_ObjectDetectionAndTracking
   ```

2. (Recommended) Create and activate a virtual environment:

   **Windows**
   ```bash
   python -m venv venv
   venv\\Scripts\\activate
   ```

   **macOS / Linux**
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```

3. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Start the application:

   ```bash
   streamlit run app.py
   ```

5. Open the local URL shown in the terminal, usually http://localhost:8501.

## How it works

- **YOLOv8n** predicts object classes and bounding boxes for each image or video frame.
- **ByteTrack** associates detections between consecutive frames and assigns track IDs.
- **OpenCV** reads video frames, draws the annotated output, and encodes the processed video.
- **Streamlit** provides the browser-based interface for uploads, settings, results, and downloads.

## Model and limitations

The app uses the pretrained COCO model `yolov8n.pt`, which recognizes the object categories included in that model. It does not identify every possible object, and tracking quality can decrease with occlusion, fast motion, low light, or low-resolution footage. The first run downloads model weights automatically.

## Internship task

This project is included as the Object Detection and Tracking task for the CodeAlpha Artificial Intelligence internship.
