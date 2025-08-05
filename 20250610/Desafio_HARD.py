acertos = 0
erros = 0
while True:
    numero = int(input("Digite o numero que deseja treinar a tabuada: "))
    for i in range(1,11):
        print(f"{numero} x {i} = ?")
        resposta = int(input("Resposta:"))
        
        if resposta == numero * i:
            print("Acertou")
            acertos += 1
        else:
            print(f"Errado!! a resposta certa é {numero * i}")
            erros += 1
            print(f"Acertos: {acertos}, Erros: {erros}")