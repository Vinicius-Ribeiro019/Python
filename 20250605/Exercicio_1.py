letra = input("Digite uma letra: ").lower()
vogal = ['a','e','i','o','u']
consoante = ['q','w','r','t','y','p','s','d','f','g','h','j','k','l','ç','z','x','c','v','b','n','m']
if letra in vogal:
    print("A letra digitada foi uma vogal!!")
elif letra in consoante:
    print("A letra digitada foi uma consoante!!")
else:
    print("O icone digitado é um símbolo!!")

