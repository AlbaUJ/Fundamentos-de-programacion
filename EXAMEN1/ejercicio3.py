'''
Ejercicio 3 . Bucles (2,5 puntos)
Escribe un programa que pida al usuario un número entero positivo y muestre por pantalla un
triángulo como el de abajo, con tantas filas como el número introducido. Al final, el programa debe
mostrar la suma de todos los números que aparecen en el triángulo.
Ejemplo para el número 4:
1
1 2
1 2 3
1 2 3 4
Suma total: 20

'''

n = int(input("Introduce un numero: "))
suma = 0

for i in range (1,n+1):
    for j in range(1,i+1):
        print(j, end="")
        suma= suma + j
    print()
print (f"suma total: {suma}" )