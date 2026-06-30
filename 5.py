#Calcular el precio final de un producto aplicando un descuento del 15%.

# Pedimos precio
precio = float(input("Ingrese el precio: "))

# Calculamos descuento
descuento=precio*0.15

# Restamos descuento
final=precio-descuento

# Mostramos resultado
print("Precio final:", final)