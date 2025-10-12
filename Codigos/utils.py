import cv2
import matplotlib.pyplot as plt

def save_frame(frame, filename="frame_salvo.jpg"):
    """Salva o frame atual e retorna o nome do arquivo salvo."""
    cv2.imwrite(filename, frame)
    print(f"📸 Frame salvo como {filename}")
    return filename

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

