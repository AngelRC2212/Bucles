while True:
    letra= input("Ingresa letra(Espacio terminado)")
    if letra==" ":
        break
    letra = letra.lower()
    if letra in "aeiou":
        print("Vocal")
    else:
        print("Constante")
print("Programa Finalizado")