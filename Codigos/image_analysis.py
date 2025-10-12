import cv2
import matplotlib.pyplot as plt
from detectors import verificar_acesso

def analyze_face_components(image_path):
    """Analisa se há rosto completo e desenha retângulos das partes do rosto."""

    # === Carregando os classificadores Haar ===
    face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")
    eye_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_eye.xml")

    # === Carregando a imagem ===
    img = cv2.imread(image_path)
    if img is None:
        print("❌ Erro: imagem não encontrada.")
        return

    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    faces = face_cascade.detectMultiScale(gray, 1.1, 5, minSize=(80, 80))

    if len(faces) == 0:
        print("Nenhum rosto detectado.")
    else:
        print(f"{len(faces)} rosto(s) detectado(s).")

        for (x, y, w, h) in faces:
            roi_gray = gray[y:y+h, x:x+w]
            roi_color = img[y:y+h, x:x+w]

            # === Detectar cada parte ===
            eyes = eye_cascade.detectMultiScale(roi_gray, 1.1, 8, minSize=(20, 20))

            # === Análise ===
            if len(eyes) >= 2:
                print("✅ Rosto completo identificado")
                verificar_acesso(image_path)

            else:
                print("⚠️ Rosto incompleto detectado:")
                print(f"   Olhos: {len(eyes)}")

    # === Exibe imagem com matplotlib ===
    img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    plt.imshow(img_rgb)
    plt.axis("off")
    plt.title("Detecção Facial Detalhada")
    plt.show()
