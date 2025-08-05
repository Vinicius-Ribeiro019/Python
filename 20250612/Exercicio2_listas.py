palavras = []
while True:
    pala = str(input("digite as palavras ou (0 para encerrar): "))
    if pala == "0":
        break
    palavras.append(pala)
    print(palavras)
cont = str(input("Qual é a letra que você deseja contar: "))
qnt =palavras.count(cont)
print(f"Ele aparece {qnt} vezes")
