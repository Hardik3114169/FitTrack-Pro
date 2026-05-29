import cv2

# Initialize the webcam (0 is usually the default built-in camera)
camera = cv2.VideoCapture(0)

# Start an infinite loop to continuously capture frames from the camera
while True:

    # Read the current frame from the camera
    # 'ret' is a boolean indicating if the frame was read successfully
    ret, frame = camera.read()

    # Display the captured frame in a window named "Face Attendance"
    cv2.imshow(
        "Face Attendance",
        frame
    )

    # Wait for 1 millisecond for a key press
    key = cv2.waitKey(1)

    # If the ENTER key (key code 13) is pressed, capture the photo
    if key == 13:

        # Save the current frame to the temp directory as 'current_face.jpg'
        cv2.imwrite(
            "temp/current_face.jpg",
            frame
        )

        # Break out of the loop after capturing the image
        break

# Release the camera hardware resource so other apps can use it
camera.release()

# Close all OpenCV windows
cv2.destroyAllWindows()