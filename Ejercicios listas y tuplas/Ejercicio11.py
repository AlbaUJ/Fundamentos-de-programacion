'''
Ejercicio 11
Escribir un programa que almacene los vectores (1,2,3) y (-1,0,2) en dos listas y
muestre por pantalla su producto escalar

'''

vector1 = [1,2,3]
vector2 = [-1,0,2]

resultado = 0

for i in range(3) :
    producto_escalar= vector1[i] * vector2[i] # calcula el vector de cada una de las posiciones
    resultado = resultado + producto_escalar # suma el producto escalar de las tres posiciones
print (f" El producto escalar es: {resultado}")