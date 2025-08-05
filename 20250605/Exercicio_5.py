idade_mediam = 0
idade_mediaf = 0
idade_f = 0
idade_m = 0
feminino = 0
masculino = 0
for i in range(5):
    idade = int(input("Qual é sua idade: "))
    sexo = str(input("Qual é seu sexo(m/f): ")).lower()
    if sexo == "f":
        feminino = feminino +1
        idade_f = idade_f + idade
    elif sexo == "m":
        masculino = masculino +1
        idade_m = idade_m + idade
    else : 
        print('Genero não indentificado')
idade_mediat = (idade_m + idade_f)/5
idade_mediam = idade_m/masculino
idade_mediaf = idade_f/feminino


print(f"a idade media total foi {idade_mediat} e a quantidade de homen foram {masculino} e a quantidade de mulheres foram {feminino}, a idade media dos homens é {idade_mediam}, e as das mulheres é {idade_mediaf}")

    
    
