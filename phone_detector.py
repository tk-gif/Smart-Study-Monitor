from ultralytics import YOLO

class PhoneDetector:

    def __init__(self):
        print("Loading YOLO model...")
        self.model = YOLO("yolov8n.pt")
        print("YOLO loaded successfully!")

    def detect_phone(self, frame):

        results = self.model.predict(frame, verbose=False)

        for result in results:
            for box in result.boxes:

                class_id = int(box.cls[0])

                if self.model.names[class_id] == "cell phone":
                    return True

        return False