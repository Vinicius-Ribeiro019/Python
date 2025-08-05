lista = []
soma = 0
while True:
    num = int(input("Digite um numero inteiro(0 para sair): "))
    if num ==0:
        break
    lista.append(num)
    soma = soma + num     
num_par = []
num_impar = []
for i in lista:
    if i % 2 == 0:
        num_par.append(i)
        num_par.sort()
    else:
        num_impar.append(i)
        num_impar.sort()
print(lista)
print(num_par)
print(num_impar)
print(soma)