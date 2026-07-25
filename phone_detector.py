from ultralytics import YOLO
import cv2


class PhoneDetector:

    def __init__(self):
        print("Loading YOLO model...")
        self.model = YOLO("yolov8s.pt")
        print("YOLO loaded successfully!")

        # Minimum confidence required
        self.confidence_threshold = 0.55

    def detect_phone(self, frame):

        phone_found = False

        results = self.model.predict(frame, verbose=False)

        for result in results:

            for box in result.boxes:

                class_id = int(box.cls[0])
                confidence = float(box.conf[0])

                class_name = self.model.names[class_id]

                if (
                    class_name == "cell phone"
                    and confidence >= self.confidence_threshold
                ):

                    phone_found = True

                    # Bounding box coordinates
                    x1, y1, x2, y2 = map(int, box.xyxy[0])

                    # Draw rectangle
                    cv2.rectangle(
                        frame,
                        (x1, y1),
                        (x2, y2),
                        (0, 255, 0),
                        2
                    )

                    # Draw confidence label
                    label = f"Phone {confidence*100:.0f}%"

                    cv2.putText(
                        frame,
                        label,
                        (x1, y1 - 10),
                        cv2.FONT_HERSHEY_SIMPLEX,
                        0.6,
                        (0, 255, 0),
                        2
                    )

        return phone_found