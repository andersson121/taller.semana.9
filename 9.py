#Sumar los dígitos de un número entero (ej. 123 → 1+2+3 = 6)

numero=int(input("Ingrese su numero: "))
suma=0
print(numero)

while numero > 0:
    suma+= numero % 10
    numero//=10

print(suma)


