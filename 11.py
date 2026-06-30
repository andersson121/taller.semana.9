#Crear el juego de Piedra, Papel o Tijera contra la computadora.

c=2
print("1.piedra")
print("2.papel")
print("3.tijeras")

opcion=int(input("Ingrese su opcion: "))

if c==opcion:
    print("empate")

elif c<opcion:
    print("ganaste")

elif c>opcion:
    print("perdiste bro ;)")
