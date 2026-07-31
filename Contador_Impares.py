n = int(input("Numero psitivo"))
i=1
while True:
    if i % 2 != 0: 
        print(i, end="")
    i +=1
    if i ==n:
        break
print("\nFin Se mostrarta los numeros impares hasta ", n)
