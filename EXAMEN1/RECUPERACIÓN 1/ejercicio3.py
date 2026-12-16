secreto = 37
contador = 1 # empieza en uno por si se acierta la primera vez
numero =  int(input("dime el numero: "))

while numero != secreto:
    if numero < secreto: 
        print("el numero es mayor")
    else: 
        print("el numero es menor")
    
    contador = contador + 1
    numero = int(input("dime el numero: "))

print(f"el numero es correcto, lo has adivinado en {contador} intentos")