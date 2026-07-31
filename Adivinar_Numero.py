import random
secreto = random.randint(1,100)
while True:
    intento= int(input("Adivina(1/100)"))
    if intento < secreto:
        print("Demasiado bajo")
    elif intento > secreto:
        print("Demasiado alto")
    else:
        print("Correcto era: ", secreto)
        break
print("juego terminado ", secreto)