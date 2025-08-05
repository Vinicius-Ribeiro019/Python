lista = []
while True:
    num = int(input("Digite um numero inteiro(0 para sair): "))
    if num ==0:
        break
    lista.append(num)
    lista.sort() 

sem_r = []
com_r = []
for i in lista:
    if lista.count(i) > 1:
        com_r.append(i)
        com_r.sort()
    else:
        sem_r.append(i)
        sem_r.sort()
print(lista)
print(com_r)
print(sem_r)