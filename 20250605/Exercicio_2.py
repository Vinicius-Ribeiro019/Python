frase = input("Digite uma frase: ").lower()
quantidade = 0
for letra in frase:
    if letra in "aeiou":
        quantidade = quantidade + 1
print(f"Você digitou {quantidade} de vogais!!")


