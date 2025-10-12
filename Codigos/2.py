import cv2
import matplotlib.pyplot as plt
from time import sleep

eye_cascade = cv2.CascadeClassifier(
    cv2.data.haarcascades + 'haarcascade_eye.xml'
)
face_classifier = cv2.CascadeClassifier(
    cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
)
video_capture = cv2.VideoCapture(0)

def detect_bounding_box(vid):
    gray_image = cv2.cvtColor(vid, cv2.COLOR_BGR2GRAY)
    faces = face_classifier.detectMultiScale(gray_image, 1.1, 5, minSize=(40, 40))
    for (x, y, w, h) in faces:
        cv2.rectangle(vid, (x, y), (x + w, y + h), (0, 255, 0), 4)
    return faces

def detect_eyes(vid):
    faces = detect_bounding_box(vid)
    eye_rect = eye_cascade.detectMultiScale(vid, scaleFactor=1.2, minNeighbors=5)
    for (x, y, w, h) in eye_rect:
        cv2.rectangle(vid, (x, y), (x + w, y + h), (255, 255, 255), 2)
        if (x, y, w, h):
            return True


while True:
    result, video_frame = video_capture.read()
    if not result:
        break

    faces = detect_eyes(video_frame)
    cv2.imshow("My Face Detection Project", video_frame)

    key = cv2.waitKey(1) & 0xFF
    if key == ord("q"):
        break
    elif faces:
        filename = "frame_salvo.jpg"
        cv2.imwrite(filename, video_frame)
        print(f"Frame salvo como {filename}")
        sleep(2.0)
        break
        # Mostrar a imagem salva usando matplotlib
img = cv2.imread(filename)
img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
plt.imshow(img_rgb)
plt.axis("off")
plt.title("Frame Salvo")
plt.show()

video_capture.release()
cv2.destroyAllWindows()
