import tempfile
from collections import Counter
from pathlib import Path

import cv2
import numpy as np
import streamlit as st
from PIL import Image
from ultralytics import YOLO

st.set_page_config(page_title="Object Detection & Tracking", page_icon="🎯", layout="wide")

st.title("Object Detection & Tracking")
st.write("Detect everyday objects in images and track objects across video frames using YOLO.")

MODEL_NAME = "yolov8n.pt"


@st.cache_resource
def load_model():
    """Load the small YOLOv8 model. Weights download automatically on first run."""
    return YOLO(MODEL_NAME)


def image_detections(model, image, confidence):
    image_array = np.array(image.convert("RGB"))
    result = model.predict(image_array, conf=confidence, verbose=False)[0]
    annotated = result.plot()
    annotated = cv2.cvtColor(annotated, cv2.COLOR_BGR2RGB)

    counts = Counter()
    if result.boxes is not None:
        for class_id in result.boxes.cls.tolist():
            counts[model.names[int(class_id)]] += 1
    return annotated, counts


def video_tracking(model, uploaded_file, confidence):
    suffix = Path(uploaded_file.name).suffix or ".mp4"
    input_path = None
    output_path = None
    capture = None
    writer = None

    try:
        with tempfile.NamedTemporaryFile(delete=False, suffix=suffix) as source:
            source.write(uploaded_file.getbuffer())
            input_path = source.name

        capture = cv2.VideoCapture(input_path)
        if not capture.isOpened():
            raise ValueError("The uploaded video could not be opened.")

        fps = capture.get(cv2.CAP_PROP_FPS)
        fps = fps if fps and fps > 0 else 25.0
        width = int(capture.get(cv2.CAP_PROP_FRAME_WIDTH))
        height = int(capture.get(cv2.CAP_PROP_FRAME_HEIGHT))
        if width <= 0 or height <= 0:
            raise ValueError("The video has invalid dimensions.")

        with tempfile.NamedTemporaryFile(delete=False, suffix=".mp4") as target:
            output_path = target.name

        writer = cv2.VideoWriter(
            output_path,
            cv2.VideoWriter_fourcc(*"mp4v"),
            fps,
            (width, height),
        )
        if not writer.isOpened():
            raise RuntimeError("Could not create the output video.")

        progress = st.progress(0)
        status = st.empty()
        total_frames = int(capture.get(cv2.CAP_PROP_FRAME_COUNT))
        frame_number = 0
        tracked_ids = set()
        class_counts = Counter()

        while True:
            ok, frame = capture.read()
            if not ok:
                break

            result = model.track(
                frame,
                persist=True,
                tracker="bytetrack.yaml",
                conf=confidence,
                verbose=False,
            )[0]

            annotated = result.plot()
            writer.write(annotated)
            frame_number += 1

            if result.boxes is not None and result.boxes.id is not None:
                ids = result.boxes.id.int().cpu().tolist()
                tracked_ids.update(ids)
                for class_id in result.boxes.cls.int().cpu().tolist():
                    class_counts[model.names[class_id]] += 1

            if total_frames > 0:
                progress.progress(min(frame_number / total_frames, 1.0))
            status.write(f"Processed {frame_number} frames...")

        capture.release()
        writer.release()
        capture = None
        writer = None

        if frame_number == 0:
            raise ValueError("No frames were found in the uploaded video.")

        video_bytes = Path(output_path).read_bytes()
        return video_bytes, frame_number, len(tracked_ids), class_counts

    finally:
        if capture is not None:
            capture.release()
        if writer is not None:
            writer.release()
        for path in (input_path, output_path):
            if path and Path(path).exists():
                Path(path).unlink()


with st.sidebar:
    st.header("Settings")
    confidence = st.slider("Confidence threshold", 0.10, 0.90, 0.40, 0.05)
    st.caption("Higher confidence values show fewer, more certain detections.")
    st.info("The first run downloads the YOLOv8n model weights. An internet connection is needed once.")

mode = st.radio("Choose input type", ["Image", "Video"], horizontal=True)
uploaded = st.file_uploader(
    "Upload an image" if mode == "Image" else "Upload a video",
    type=["jpg", "jpeg", "png", "webp"] if mode == "Image" else ["mp4", "avi", "mov", "mkv"],
)

if uploaded:
    if mode == "Image":
        image = Image.open(uploaded).convert("RGB")
        st.image(image, caption="Original image", use_container_width=True)

        if st.button("Detect objects", type="primary"):
            with st.spinner("Loading model and detecting objects..."):
                model = load_model()
                annotated, counts = image_detections(model, image, confidence)

            st.subheader("Detection result")
            st.image(annotated, caption="Detected objects", use_container_width=True)
            if counts:
                st.subheader("Objects found")
                st.dataframe(
                    [{"Object": name, "Count": count} for name, count in counts.most_common()],
                    use_container_width=True,
                    hide_index=True,
                )
            else:
                st.info("No objects were detected at this confidence threshold.")

            ok, encoded = cv2.imencode(".jpg", cv2.cvtColor(annotated, cv2.COLOR_RGB2BGR))
            if ok:
                st.download_button(
                    "Download annotated image",
                    data=encoded.tobytes(),
                    file_name="detected_objects.jpg",
                    mime="image/jpeg",
                )
    else:
        st.video(uploaded)
        st.caption("Video processing may take a few minutes depending on video length and your computer.")

        if st.button("Track objects", type="primary"):
            with st.spinner("Detecting and tracking objects in the video..."):
                model = load_model()
                try:
                    output, frames, unique_ids, counts = video_tracking(model, uploaded, confidence)
                except Exception as error:
                    st.error(f"Video processing failed: {error}")
                else:
                    st.success(f"Finished processing {frames} frames.")
                    col1, col2 = st.columns(2)
                    col1.metric("Frames processed", frames)
                    col2.metric("Unique tracked IDs", unique_ids)
                    st.video(output)
                    st.download_button(
                        "Download tracked video",
                        data=output,
                        file_name="tracked_objects.mp4",
                        mime="video/mp4",
                    )
                    if counts:
                        st.subheader("Detection counts across frames")
                        st.dataframe(
                            [{"Object": name, "Detections": count} for name, count in counts.most_common()],
                            use_container_width=True,
                            hide_index=True,
                        )

st.divider()
st.caption("Built with Python, Streamlit, OpenCV, and Ultralytics YOLOv8. Detection results depend on video/image quality and model confidence.")
