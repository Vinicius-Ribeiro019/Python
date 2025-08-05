numero = 0
menor = 999999
maior = 0
soma = 0
media = 0
for i in range(1,7):
    numero = int(input("Olá, escreva algum numero: "))
    if numero > maior:
        maior = numero
    if numero < menor:
        menor = numero
        soma = soma + numero
media = soma/7
print(f"o maior valor foi {maior}.")
print(f"O menor valor foi {menor}.")
print(f"A media dos números é {soma}")
   