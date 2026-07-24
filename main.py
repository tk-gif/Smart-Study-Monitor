import cv2

# Open the default webcam
cap = cv2.VideoCapture(0)

# Check if webcam opened successfully
if not cap.isOpened():
    print("Error: Could not access the webcam.")
    exit()

print("Webcam started. Press 'Q' to quit.")

while True:
    success, frame = cap.read()

    if not success:
        print("Failed to capture frame.")
        break

    # Show the webcam feed
    cv2.imshow("Smart Study Monitor", frame)

    # Press Q to quit
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# Release resources
cap.release()
cv2.destroyAllWindows()