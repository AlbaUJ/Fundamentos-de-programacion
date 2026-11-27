#Condicionales (CINE) CORREGIDO 

edad = int(input("introduce tu edad: "))
dia = input("Qué dia es hoy: ").lower()

if edad > 0:
    print("Edad negativa")
    
else: 
    if edad < 12:
        precio = 4
    elif edad <= 64: 
        precio = 7
    elif edad > 65: 
        precio = 5

    if dia == "miercoles":
        print(precio - precio*0.2)


