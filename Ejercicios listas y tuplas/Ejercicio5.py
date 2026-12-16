'''
Ejercicio 5
Escribir un programa que almacene en una lista los números del 1 al 10 y los
muestre por pantalla en orden inverso separados por comas.

'''

numeros = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
numeros.sort(reverse= True) # ordena la lista en orden descendente

print(*numeros, sep=", ")
    # * -> separa los elementos de la lista , imprime 10,9,8... en lugar de [10, 9, 8...]
    # sep=", " -> separa los elementos con comas

    # Si pusieramos solo print(*numeros) imprime 10 9 8 7 ...