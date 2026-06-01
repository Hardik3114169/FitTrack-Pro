import face_recognition
import cv2
import os
from services.member_service import MemberService
from services.attendance_service import AttendanceService
from utils.resource_path import get_writable_path


class FaceService:
    # gets the face encoding of the image
    @staticmethod
    def get_face_encoding(image_path):

        image = face_recognition.load_image_file(
            image_path
        )

        encodings = face_recognition.face_encodings(
            image
        )

        if len(encodings) == 0:
            return None

        return encodings[0]
    
    # compares the face encodings of the two images
    @staticmethod
    def recognize_face(known_image, unknown_image):

        known_encoding = (
            FaceService.get_face_encoding(
                known_image
            )
        )   

        unknown_encoding = (
            FaceService.get_face_encoding(
                unknown_image
            )
        )

        if known_encoding is None or unknown_encoding is None:

            return False

        result = face_recognition.compare_faces(
            [known_encoding],
            unknown_encoding
        )

        return result[0]
    
    # recognizes the face and marks the attendance
    @staticmethod
    def recognize_and_mark_attendance():

        camera = cv2.VideoCapture(0)

        ret, frame = camera.read()

        if not ret:

            camera.release()

            return None

        temp_path = get_writable_path("temp/current_face.jpg")
        os.makedirs(os.path.dirname(temp_path), exist_ok=True)

        cv2.imwrite(
            temp_path,
            frame
        )

        camera.release()

        members = MemberService.get_all_members()

        for member in members:

            photo_path = member[9]

            if not photo_path:

                continue

            match = FaceService.recognize_face(

                get_writable_path(photo_path),

                get_writable_path("temp/current_face.jpg")
            )

            if match:

                member_id = member[0]

                member_name = member[1]

                AttendanceService.mark_checkin(
                    member_id
                )

                return member_name

        return None