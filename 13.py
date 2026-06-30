#Sumar todos los elementos de una lista de números

lista = []
opcion = 0

while opcion <= 3:
    print("1. Ingresar mas numeros")
    print("2. Calcular")
    print("3. Salir")
    
    opcion = int(input("Ingrese la opcion: "))
    
    if opcion == 1:
        numero = int(input("Ingrese un numero: "))
        lista.append(numero)
        
    elif opcion == 2:
        suma = 0
        for numero in lista:
            suma += numero
        print(lista)    
        print("La suma de los números es: ",suma)
        
    elif opcion == 3:
        print("Saliendo...")
        break



