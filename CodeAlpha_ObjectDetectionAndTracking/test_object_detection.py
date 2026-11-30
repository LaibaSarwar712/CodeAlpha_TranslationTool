"""Small integration smoke test for the pretrained YOLO model."""
import numpy as np
from ultralytics import YOLO


def main():
    model = YOLO("yolov8n.pt")
    frame = np.zeros((320, 320, 3), dtype=np.uint8)

    prediction = model.predict(frame, conf=0.25, verbose=False)[0]
    assert prediction.orig_shape == (320, 320)

    annotated = prediction.plot()
    assert annotated.shape == frame.shape

    tracked = model.track(
        frame,
        persist=True,
        tracker="bytetrack.yaml",
        conf=0.25,
        verbose=False,
    )[0]
    assert tracked.orig_shape == (320, 320)

    print("PASS: YOLO image inference, annotation, and ByteTrack call completed.")


if __name__ == "__main__":
    main()
