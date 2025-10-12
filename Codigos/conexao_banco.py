import sqlite3

# Conecta (ou cria, se não existir) o banco de dados
conexao = sqlite3.connect("banco_biometria.unknown")
# Cria um cursor — é ele quem executa os comandos SQL
cursor = conexao.cursor()
cursor.execute("SELECT * FROM permissao")
dados = cursor.fetchall()  # retorna uma lista de tuplas
for linha in dados:
    print(linha)
