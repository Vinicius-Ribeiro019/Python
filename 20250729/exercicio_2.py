nome_arquivo = "20250729\\nomes.txt"
with open(nome_arquivo, "r") as arquivo:
    conteudo = arquivo.read()
    print(conteudo)