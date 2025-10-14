import os
import sqlite3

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
        press_enter = input("Aperte ENTER para continuar")

    if opcao == 1:
        user = input('Usuário: ')
        senha = input('Senha: ')



