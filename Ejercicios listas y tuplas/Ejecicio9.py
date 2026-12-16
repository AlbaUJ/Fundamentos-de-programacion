'''
Ejercicio 9
Escribir un programa que pida al usuario una palabra y muestre por pantalla el
número de veces que contiene cada vocal.

'''

palabra = input("dime una palabra: ")
a = 0 
e = 0
i = 0 
o = 0 
u = 0 

for j in palabra:
    if "a" == j: 
        a = a + 1
    elif "e"  == j:
        e = e + 1
    elif "i" == j:
        i = i + 1
    elif "o" == j:
        o = o + 1
    elif "u" == j:
        u = u + 1
print(f"a aparece {a} veces, e aparece {e} veces, i aparece {i} veces, o aparece {o} veces, u aparece {u} veces")

# los contadores de las vocales empiezan en 0, el for recorre cada letra y cada vez que aparece esa letra aumenta el contador