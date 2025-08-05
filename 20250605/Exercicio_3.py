while True:
    nome = input("Digite seu nome de usuário: ")
    senha = input("Digite sua senha: ")
    if nome == senha:
        print("Algo deu errado")
    else:
        print("Seu nome e senha estão certos")
        break
