import os
from Codigos.utils import carregar_imagem_sqlite, liberar_acesso
from utils import verificar_acesso, verificar_usuario, criar_usuario, analyze_face_components, captura, verificar_acesso_biometrico
import sqlite3

con = sqlite3.connect("banco_biometria.sqlite") # cria ou abre o banco
cur = con.cursor() # cria o cursor (executa comandos SQL)
orientações = """
** ORIENTAÇÕES **
1. Certifique-se de que o ambiente está bem iluminado, mas evite luz muito forte diretamente em seu rosto.
2. Não use acessórios que cubram o rosto, como óculos, bonés, toucas, chapéus ou capacetes.
3. Mantenha o rosto na posição vertical e centralizado. 
3. Evite inclinar a cabeça ou ficar muito distante. 
4. Garanta que apenas o seu rosto apareça na imagem. Se outros rostos aparecerem, o sistema pode falhar. 

** SISTEMA **
Pressione "s" para tirar a foto;
Pressione "q" para fechar;

Pressione ENTER para prosseguir para o reconhecimento facial"""

def pausa():
    input("Aperte ENTER para continuar...") 
opcao = 0
while opcao != 3:
    os.system('cls')
    opcao = int(input("""
1. Login
2. Cadastrar
3. Sair
Escolha uma das opções: """))
    # Tratar opções inválidos
    if opcao > 3 or opcao <= 0:
        print("Digite uma opção válida")

    if opcao == 1:  # Login
        usuario = input('Usuário: ')
        senha = input('Senha: ')
        if not verificar_usuario(usuario, cur):
            print("Usuário não encontrado")    
        elif not verificar_acesso(usuario, senha, cur):
            print("Senha incorreta")    
        else:
            input(orientações)

            verificacao = liberar_acesso(usuario, cur)
            if verificacao:
                print('Acesso liberado')
            else:
                print('Faces não correspondentes, tente novamente mais tarde')

    if opcao == 2:  # Cadastro
        usuario = input('Usuário: ')
        senha = input('Senha: ')
        if not verificar_usuario(usuario, cur):
            input(orientações)
            face_img = captura()
            verificar_img = analyze_face_components(face_img)
            if verificar_img:
                criar_usuario(usuario, senha, face_img, cur)
                con.commit()
                print('Usuário criado com sucesso')


        else:
            print("Nome de usuário indisponível, faça o cadastro novamente.")

    pausa()

con.close()


