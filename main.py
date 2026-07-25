import cv2

from timer import StudyTimer
from phone_detector import PhoneDetector
from session_logger import StudyLogger

# -----------------------------
# Initialize Modules
# -----------------------------
timer = StudyTimer()
phone_detector = PhoneDetector()
logger = StudyLogger()

cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("Could not open webcam.")
    exit()

print("Smart Study Monitor Started")
print("Press Q to Quit")

logged = False

while True:

    success, frame = cap.read()

    if not success:
        break

    # Flip camera for mirror view
    frame = cv2.flip(frame, 1)

    # Resize camera
    frame = cv2.resize(frame, (1000, 700))

    study_time = timer.get_time()

    phone_detected = phone_detector.detect_phone(frame)

    # -----------------------------
    # Dashboard Panel
    # -----------------------------
    overlay = frame.copy()

    cv2.rectangle(
        overlay,
        (15, 15),
        (360, 185),
        (35, 35, 35),
        -1
    )

    cv2.addWeighted(
        overlay,
        0.55,
        frame,
        0.45,
        0,
        frame
    )

    # -----------------------------
    # Title
    # -----------------------------
    cv2.putText(
        frame,
        "SMART STUDY MONITOR",
        (30, 45),
        cv2.FONT_HERSHEY_DUPLEX,
        0.85,
        (255, 255, 255),
        2
    )

    # -----------------------------
    # Timer
    # -----------------------------
    cv2.putText(
        frame,
        "Study Time",
        (30, 85),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.65,
        (220, 220, 220),
        2
    )

    cv2.putText(
        frame,
        study_time,
        (210, 85),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.75,
        (0, 255, 255),
        2
    )

    # -----------------------------
    # Phone Status
    # -----------------------------
    cv2.putText(
        frame,
        "Phone Status",
        (30, 125),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.65,
        (220, 220, 220),
        2
    )

    if phone_detected:

        status = "DETECTED"
        colour = (0, 0, 255)

    else:

        status = "CLEAR"
        colour = (0, 255, 0)

    cv2.putText(
        frame,
        status,
        (210, 125),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.75,
        colour,
        2
    )

    # -----------------------------
    # Footer
    # -----------------------------
    cv2.putText(
        frame,
        "Press Q to Exit",
        (30, 165),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.55,
        (180, 180, 180),
        1
    )

    # -----------------------------
    # Save session once
    # -----------------------------
    if not logged and timer.get_seconds() >= 60:
        logger.save_session(timer.get_seconds())
        logged = True

    cv2.imshow("Smart Study Monitor", frame)

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()