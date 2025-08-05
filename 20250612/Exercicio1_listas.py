lista = []
soma = 0
maior = 0
menor = 9999999
mult = 1
while True:
    num = int(input("Escrevas os numeros (ou 0 para encerrar): "))
    if num > maior:
        maior = num
    soma += num
    if num == 0:
        break
    if num < menor:
        menor = num
    mult *= num
    lista.append(num)
    print(lista)
print(f"A soma da sua lista é {soma}")
print(f"O multiplo da sua lista é {mult}")
print(f"O maior numero da sua lista é {maior}")
print(f"O menor numero da lista é {menor}")
