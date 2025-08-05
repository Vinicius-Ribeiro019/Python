import random
nomes = []
while True:
    nome = str(input("digite os nomes (sair para encerrar): "))
    if nome.lower() == "sair":
        break
    nomes.append(nome)

sorteados = []
while len(nomes):
    sorteio = random.choice(nomes)
    if sorteio not in sorteados:
        sorteados.append(sorteio)
        nomes.remove(sorteio)
print(nomes)
print(sorteados)
print("Sorteio finalizado!!!")