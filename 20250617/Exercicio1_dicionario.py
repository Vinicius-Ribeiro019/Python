palavras = {
    "cachorro" : "dog",
    "gato" : "cat",
    "casa" : "house",
    "cavalo" : "horse",
    "dinheiro" : "money"
}
print("**"*30)
for chave, valor in palavras.itens():
    print(f"A {chave} traduzido em ingles é {valor}")
print("**"*30)
while True:
    tradução = input("Informe o produto a ser pesquisado (escreva 'fim' para sair): ")
    if tradução == 'fim':
        break
    if tradução in palavras:
        print(f"A tradução de {tradução} é {palavras[tradução]}")
    else:
        print(f"A tradução {tradução} não foi encontrado")