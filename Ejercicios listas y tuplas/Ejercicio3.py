'''
Ejercicio 3

Escribir un programa que almacene las asignaturas de un curso (por ejemplo
Matemáticas, Física, Química, Historia y Lengua) en una lista, pregunte al usuario la
nota que ha sacado en cada asignatura, y después las muestre por pantalla con el
mensaje En <asignatura> has sacado <nota> donde <asignatura> es
cada una des las asignaturas de la lista y <nota> cada una de las correspondientes
notas introducidas por el usuario.

'''

asignaturas = ["Matemáticas", "Física", "Química", "Historia", "Lengua"]
nota = []

for i in asignaturas:
    pregunta = input(f"que nota has sacado en {i}: ")
    nota.append(pregunta) # añade las notas a la lista pregunta
for j in range (len(asignaturas)): # el len cuenta cuantas asignaturas hay en la lista, tambien se podria hacer con un range(5) si fueran 5 asignaturas
    print (f"En {asignaturas[j]} has sacado {nota[j]}", end=", ")
