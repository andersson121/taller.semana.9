#FizzBuzz: Imprimir números del 1 al 100. Si es múltiplo de 3 imprime "Fizz",si es de 5 "Buzz", y si es de ambos "FizzBuzz"

buzz=0
fizz=0

numero=int(input("Ingrese un numero del 1 al 100: "))

if numero %3==0 and numero %5==0:
    print("fizzbuzz")

elif numero %3==0:
    print("fizz")

elif numero %5==0:
    print("buzz")

