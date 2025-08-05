altura = float(input("Digite a altura do reservatório(em centimetros): "))
largura = float(input("Digite a largura do reservatório(em centimetros): "))
comprimento = float(input("Digite o comprimento do reservatório(em centimetros): "))
consumo = float(input("Digite o consumo medio diário(considere cada litro 1000cm³): "))
volume = altura*largura*comprimento
litros = volume/1000
print(f"A capacidade total do reservatorio é {litros}")
autonomia = litros/consumo
if autonomia < 2:
   print(f"Seu consumo esta elevado,sua autonomia é {autonomia} dias")
elif autonomia < 7 and 2:
   print(f"Seu consumo esta moderado,sua autonomia é {autonomia} dias")
else:
   print(f"Seu consumo esta reduzido,sua autonomia é {autonomia} dias ")
