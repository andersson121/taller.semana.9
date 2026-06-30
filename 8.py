#Imprimir la tabla de multiplicar de un número dado.

# Pedimos número
numero = int(input("Ingrese un número: "))

# Repetimos del 1 al 10
for i in range(1,11):
    print(i,"",(numero*i))
   