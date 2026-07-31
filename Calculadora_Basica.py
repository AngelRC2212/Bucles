while True:
    print("1.suma 2.resta 3.multi 4. divi 5.salir")
    op = int(input("Opcion"))
    if op == 5:
        break
    a = float(input("Primer Numero"))
    b = float(input("Segundo Numero"))
    match op:
        case 1: print(a+b)
        case 2: print(a-b)
        case 3: print(a*b)
        case 4: 
            if b!=0:
                print(a/b)
            else:
                print("Error")
    resp = input("Deseas continuar(s/n)?").lower()
    if resp == 'n':
        break