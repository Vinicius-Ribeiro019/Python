lista={}
for i in range(3):
    fruta = str(input("Digite o nome da fruta: "))
    valor = float(input("Digite o valor por kg: "))
    lista[fruta]=valor
for chave,valor in lista.itens():
    print(f"O {chave} custa R$ {valor}")
     