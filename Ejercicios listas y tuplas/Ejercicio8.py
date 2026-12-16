'''
Ejercicio 8
Escribir un programa que pida al usuario una palabra y muestre por pantalla si es un
palíndromo. (palabra que se escribe igual de derecha a izquierda, como oso o radar)

'''

palabra = input("dime una palabra: ")


reversa = (palabra[::-1])  #invierte la palabra y con el if comprueba si es igual la palabra que su reversa
if palabra == reversa:
    print ("es un palíndromo")
else: 
    print ("no es un palíndromo")
