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

con = sqlite3.connect("Codigos/banco_biometria.sqlite") # cria ou abre o banco
cur = con.cursor() # cria o cursor (executa comandos SQL)

def verificar_usuario(usuario):
    cur.execute(f"""
        SELECT nome FROM usuarios WHERE nome = '{usuario}'
    """)
    if cur.fetchone() == None:
        return False
    else:
        return True

def verificar_acesso(usuario, senha):
    cur.execute(f"""
    SELECT senha FROM usuarios WHERE nome = '{usuario}'
    """)
    teste = cur.fetchone()[0]
    
    if senha == teste:
        return True
    else:
        return False

    
    
print(verificar_acesso('nome1', 'senha1'))
    
    
def ler():
    cur.execute("""SELECT * from usuarios""")

def criar_usuario(nome, senha, id_permissao):
   
    cur.execute(f"""
        INSERT INTO usuarios (nome,senha, id_permissao)
        VALUES('{nome}','{senha}', '{id_permissao}');
    """)
    con.commit()

verificar_usuario('nome')