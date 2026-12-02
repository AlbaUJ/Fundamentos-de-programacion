'''
Ejercicio 4 . Ejercicio integrador (2,5 puntos)
Una aplicación exige que las contraseñas cumplan estos dos requisitos:
• Tener al menos 8 caracteres.
• Contener al menos un dígito.
Escribe un programa que pida al usuario una contraseña hasta que introduzca una válida. Cada
vez que la contraseña no sea válida, el programa debe indicar todos los requisitos que no cumple.
Cuando por fin sea válida, debe mostrar Contraseña aceptada.
Pista: el método de cadena isdigit() indica si un carácter es un dígito


FORMA SIMPLE HECHA SIN ISDIGIT 

'''
salida = 0
contador = 0


while salida != 1:
    password = input("dime la contraseña: ")        
    if len(password) >=8:
        salida=1
    else:
         print("contraseña incorrecta")
print("contraseña correcta")








