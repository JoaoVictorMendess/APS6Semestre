import cv2
from utils import save_frame, show_image
from image_analysis import analyze_face_components
from time import sleep

def main():
    video_capture = cv2.VideoCapture(0)

    while True:
        result, frame = video_capture.read()
        if not result:
            break

        cv2.imshow("My Face Detection Project", frame)

        key = cv2.waitKey(1) & 0xFF
        if key == ord("q"):
            break
        if key == ord("s"):
            filename = "frame_salvo.jpg"
            print(f"Frame salvo como {filename}")
            analyze_face_components(filename)

    video_capture.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()
