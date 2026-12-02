'''
Ejercicio 2 . Cadenas de caracteres (2,5 puntos)
Los productos de un almacén se identifican con un código con el formato CAT-NNNN-AA, donde
CAT son tres letras que indican la categoría, NNNN es el número del producto con cuatro dígitos y
AA son las dos últimas cifras del año de alta (por ejemplo, ele-0452-24).
Escribe un programa que pregunte por un código de producto y muestre por pantalla, en líneas
distintas:
• La categoría en mayúsculas.
• El número del producto sin los ceros de la izquierda.
• El año de alta con cuatro cifras (se supone que todos los años son del siglo XXI).
Si el código no está formado por tres partes separadas por guiones, el programa debe mostrar
Formato incorrecto.
Ejemplo: ele-0452-24 → Categoría: ELE / Número: 452 / Año: 2024

'''


codigo= input("codigo de producto:")

codigo = codigo.split("-")
print(f"{codigo[0].upper()}")
print(int(f"{codigo[1]}"))
print(f"20{codigo[2]}")