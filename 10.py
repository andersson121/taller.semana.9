#Juego de adivinar el número: la PC elige un random y tú debes adivinarlo con pistas de "mayor/menor".


numero=5

while 3==3:
    opcion=int(input("Ingrese un numero: "))

    if numero == opcion:
        print("adivinaste...")
        break
    elif numero>opcion:
        print("El numero es mayor")
    
    elif numero<opcion:
        print("El numero es menor")


    
    
