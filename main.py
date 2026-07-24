import cv2
from timer import StudyTimer

# Start the timer
timer = StudyTimer()

# Open the webcam
cap = cv2.VideoCapture(0)

# Check if webcam opened successfully
if not cap.isOpened():
    print("Error: Could not access the webcam.")
    exit()

print("Smart Study Monitor Started!")
print("Press 'Q' to Quit.")

while True:

    # Read a frame from the webcam
    success, frame = cap.read()

    if not success:
        print("Failed to capture frame.")
        break

    # Get current study time
    study_time = timer.get_time()

    # Display study timer
    cv2.putText(
        frame,
        f"Study Time: {study_time}",
        (20, 40),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.8,
        (0, 255, 0),
        2
    )

    # Show webcam
    cv2.imshow("Smart Study Monitor", frame)

    # Press Q to quit
    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

# Release resources
cap.release()
cv2.destroyAllWindows()