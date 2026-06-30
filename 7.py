#Verificar si un número es primo

# Pedimos número
numero = int(input("Ingrese un número: "))

# Variable para controlar
primo = True

if numero <=1:
    print("no es primo")

else:
    for i in range(2, numero):
        if numero % i==0:
            primo=False

    if primo==True:
        print("Es primo")
    else:
        print("No es primo")

        

