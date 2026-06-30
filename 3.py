#Determinar si un número ingresado es par o impar

# Pedimos un número
numero = int(input("Ingrese un número: "))

# Revisamos el residuo if=si la condición se cumple
if numero % 2 == 0:
    print("Es par")
else:
    print("Es impar")

    # else=si no se cumple
    