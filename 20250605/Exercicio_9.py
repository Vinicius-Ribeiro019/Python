mediafebre = 0 
medianormal = 0
mediafebril = 0
mediaalta = 0
medianormalp = 0
mediafebrilp = 0
mediafebrep = 0
mediaaltap = 0
mediatotal = 0

while True:
    temp = float(input("Digite sua temperatura (digite 0 para sair): "))

    if temp == 0:
            break
    else:
          
        if temp <= 37.2:
            print("Sua temperatura esta normal")
            medianormal = medianormal + temp
            medianormalp = medianormalp + 1
        elif temp > 37.3 and temp <= 38:
            print("Você esta em estado febril")
            mediafebril = mediafebril + temp
            mediafebrilp = mediafebrilp + 1
        elif temp < 38.1 and temp <= 39:
            print("Você esta com febre")
            mediafebre = mediafebre + temp
            mediafebrep = mediafebrep + 1
        else:
            print("Você esta com febre alta")
            mediaalta = mediaalta + temp
            mediaaltap = mediaaltap +1
if medianormalp > 0:
   mediatempnormal = medianormal/medianormalp
   print(f"A quantidade de pessoas que foram analisadas na categoria temperatura normal foi {medianormalp}, e a temperatura media foi {mediatempnormal}")
if mediafebrilp > 0:
   mediatempfebril = mediafebril/mediafebrilp
   print(f"A quantidade de pessoas que foram analisadas na categoria temperatura febril foi {mediafebrilp}, e a temperatura media foi {mediatempfebril}")
if mediafebrep > 0:
   mediatempfebre = mediafebre/mediafebrep
   print(f"A quantidade de pessoas que foram analisadas na categoria temperatura febre foi {mediafebrep}, e a temperatura media foi {mediatempfebre}")
if mediaaltap > 0:
   mediatempalta = mediaalta/mediaaltap
   print(f"A quantidade de pessoas que foram analisadas na categoria temperatura alta foi {mediaaltap}, e a temperatura media foi {mediatempalta}")
totalpessoas = medianormalp+mediafebrilp+mediafebrep+mediaaltap
totaltemp = medianormal+mediafebril+mediafebre+mediaalta
mediatemptotal = totaltemp/totalpessoas
print(f"A media de temperatura total foi {mediatemptotal}")    
        
    

         