import os
from utils import verificar_acesso, verificar_usuario, criar_usuario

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
    if opcao == 1:
        usuario = input('Usuário: ')
        senha = input('Senha: ')
        if verificar_usuario(usuario) == False:
            print("Usuário não encontrado")    
        elif verificar_acesso(usuario,senha) == False:
            print("Senha incorreta")    
        else:
            print("Login feito com sucesso!")
    if opcao == 2:
        usuario = input('Usuário: ')
        senha = input('Senha: ')
        id_permissao = input('Id permissão: ')
        if verificar_usuario(usuario) == False:
            criar_usuario(usuario, senha, id_permissao)
            print(f"Usuário {usuario} criado com sucesso!")
        else:
            print("Nome de usuário indisponível, faça o cadastro novamente.")
    if opcao > 3 or opcao <= 0:
        print("Digite uma opção válida")  
    pausa()



