#Calcular el IMC (Índice de Masa Corporal) a partir de peso y altura.  IMC=peso/altura(al cuadrado)

#Damos datos para que ingrese peso o altura 

peso=float(input("Ingrese su peso: "))
altura=float(input("Ingrese su altura: "))

# formula reemplazando 
IMC=peso/altura*altura

# Imprimimos el valor
print("Su IMC es: ", IMC)



