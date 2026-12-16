'''
Ejercicio 7
Escribir un programa que almacene el abecedario en una lista, elimine de la lista las
letras que ocupen posiciones múltiplos de 3, y muestre por pantalla la lista
resultante.

'''

abecedario = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j','k', 'l', 'm', 'n', 'ñ', 'o', 'p', 'q', 'r', 's','t', 'u', 'v', 'w', 'x', 'y', 'z']
resultado=[]

for i in range (27): 
    if (i + 1) % 3 != 0: # si el numero no es multiplo de 3 lo guarda en abecedario 
        resultado.append(abecedario[i]) # añade el valor a la lista: resultado

print(resultado)    


# % calcula el resto de la division
# En el if, si el resto de dividir i+1 entre 3 es distinto de 0 añade la letra de esa posición en resultado