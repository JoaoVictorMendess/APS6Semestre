import cv2
import matplotlib.pyplot as plt
import sqlite3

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

### SQL

con = sqlite3.connect("banco_biometria.sqlite") # cria ou abre o banco
cur = con.cursor() # cria o cursor (executa comandos SQL)

def verificar_usuario(usuario):
    cur.execute(f"""
        SELECT nome FROM usuarios WHERE nome = '{usuario}'
    """)
    print(cur.fetchone())

def verificar_acesso(usuario, senha):
    cur.execute(f"""
    SELECT nome, senha FROM usuarios WHERE nome = '{usuario}'
""")
    
def ler():
    cur.execute("""SELECT * from usuarios""")

def criar_usuario(nome, senha, id_permissao):
    sql_insert = """
    INSERT INTO usuarios (nome, senha, id_permissao) 
    VALUES (?, ?, ?)
    """