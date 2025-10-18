import cv2
import matplotlib.pyplot as plt
import sqlite3
import numpy as np
from deepface import DeepFace

### IMAGEM
def analyze_face_components(img):
    # === Carregando os classificadores Haar ===
    face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")
    eye_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_eye.xml")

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
                return True

            else:
                print("⚠️ Rosto incompleto:")
                print(f"   Olhos: {len(eyes)}")
                return False

def captura():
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
            imagem = frame.copy()
            print('Frame Salvo')
            video_capture.release()
            cv2.destroyAllWindows()
            return imagem
    video_capture.release()
    cv2.destroyAllWindows()

def verificar_acesso_biometrico(imagem, imagem_banco):# Caminhos para as imagens
    imagem_referencia = imagem_banco
    imagem_entrada = imagem

    # 1. Chamada da função verify
    resultado_verificacao = DeepFace.verify(
        imagem_referencia,
        imagem_entrada,
    )
    if resultado_verificacao['verified']:
        return True
    else:
        return False

def show_image(image_path, title="Imagem"):
    """Mostra a imagem com matplotlib."""
    img = cv2.imread(image_path)
    if img is None:
        print("Erro ao abrir a imagem.")
        return
    img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    plt.imshow(img_rgb)
    plt.axis("off")
    plt.title(title)
    plt.show()

def liberar_acesso(usuario, cur):
    face = captura()
    verificar_componentes = analyze_face_components(face)
    if verificar_componentes:
        imagem_banco = carregar_imagem_sqlite(usuario, cur)
        verificar_biometria = verificar_acesso_biometrico(face, imagem_banco)
        if verificar_biometria:
            return True
        else:
            return False

### SQL
def verificar_usuario(usuario, cur):
    cur.execute(f"""
        SELECT nome FROM usuarios WHERE nome = '{usuario}'
    """)
    if cur.fetchone() == None:
        return False
    else:
        return True

def verificar_acesso(usuario, senha, cur):
    cur.execute(f"""
    SELECT senha FROM usuarios WHERE nome = '{usuario}'
    """)
    senha_no_banco = cur.fetchone()[0]
    
    if senha == senha_no_banco:
        return True
    else:
        return False

def criar_usuario(nome, senha, imagem, cur):
    # Converte o frame em bytes (JPEG em memória)
    _, buffer = cv2.imencode('.jpg', imagem)
    imagem_bytes = buffer.tobytes()
    cur.execute("""
        INSERT INTO usuarios (nome, senha, id_permissao, dados_face)
        VALUES (?, ?, 0, ?);
    """, (nome, senha, imagem_bytes))

def carregar_imagem_sqlite(usuario, cur):
    cur.execute(f"""
    SELECT dados_face 
    FROM usuarios 
    WHERE nome = '{usuario}'
    """)
    dado = cur.fetchone()
    if dado:
        # Converte os bytes de volta para array OpenCV
        imagem_bytes = dado[0]
        np_arr = np.frombuffer(imagem_bytes, np.uint8)
        imagem = cv2.imdecode(np_arr, cv2.IMREAD_COLOR)
        return imagem
    return None
