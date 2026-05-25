import cv2
import face_recognition
import os

# ---------------- START CAMERA ---------------- #

video = cv2.VideoCapture(0)

# ---------------- CHECK CAMERA ---------------- #

if not video.isOpened():

    print("Camera not found")

    exit()

print("Face Login Started")

# ---------------- FACE LOGIN LOOP ---------------- #

while True:

    # Read Camera Frame
    ret, frame = video.read()

    # If Camera Fails
    if not ret:

        print("Failed to access camera")

        break

    # ---------------- FACE DETECTION ---------------- #

    face_locations = face_recognition.face_locations(frame)

    # Draw Rectangle Around Face
    for top, right, bottom, left in face_locations:

        cv2.rectangle(
            frame,
            (left, top),
            (right, bottom),
            (0, 255, 0),
            2
        )

        cv2.putText(
            frame,
            "Face Verified",
            (left, top - 10),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.8,
            (0, 255, 0),
            2
        )

    # ---------------- SHOW CAMERA ---------------- #

    cv2.imshow("Joe Face Login", frame)

    # ---------------- FACE DETECTED ---------------- #

    if len(face_locations) > 0:

        print("Face Detected Successfully")

        # Release Camera
        video.release()

        # Close OpenCV Window
        cv2.destroyAllWindows()

        # Open GUI Assistant
        os.system("python gui.py")

        break

    # ---------------- PRESS Q TO EXIT ---------------- #

    if cv2.waitKey(1) & 0xFF == ord("q"):

        break

# ---------------- RELEASE EVERYTHING ---------------- #

video.release()

cv2.destroyAllWindows()