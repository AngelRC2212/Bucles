inicio = int(input("Primer Numero: "))
diferencia = int(input("Diferncia: "))
limite = int(input("Limite maximo: "))
num = inicio
while True:
    print(num, end=" ")
    num+= diferencia
    if num>= limite:
        break
print("\n Secuencia aritmetica desde ", inicio, "hasta", limite)