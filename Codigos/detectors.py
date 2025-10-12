from deepface import DeepFace

def verificar_acesso(imagem_path):# Caminhos para as imagens de teste
    imagem_referencia = "img1.jpg"
    imagem_entrada = imagem_path

    # 1. Chamada da função verify
    resultado_verificacao = DeepFace.verify(
        imagem_referencia,
        imagem_entrada,
    )

    # 2. Processamento e apresentação dos resultados
    print("\n--- Relatório de Verificação ---")
    print(f"Resultado da Verificação: {resultado_verificacao['verified']}")
    print(f"Distância Encontrada: {resultado_verificacao['distance']:.4f}")

    if resultado_verificacao['verified']:
        print("ACESSO PERMITIDO: As faces correspondem.\n\n")
        print("---------- Resultado detalhado ---------\n")
        print(resultado_verificacao)
    else:
        print("ACESSO NEGADO: As faces não correspondem.\n\n")
        print("---------- Resultado detalhado ----------\n")
        print(resultado_verificacao)
