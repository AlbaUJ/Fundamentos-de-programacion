'''
Ejercicio 4
Escribir un programa que pregunte al usuario los números ganadores de la lotería
primitiva, los almacene en una lista y los muestre por pantalla ordenados de menor
a mayor

'''
ganadores = []

for i in range (1,6+1):
    numero = int(input(f"dime el numero {i} ganadores de la primitiva: "))
    ganadores.append(numero)
ganadores.sort() # ordena la lista en orden ascendente 
print(f"los numeros ganadores de la primitiva son: {ganadores}")