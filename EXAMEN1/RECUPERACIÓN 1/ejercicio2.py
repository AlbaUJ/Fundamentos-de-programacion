n = int(input("dime un numero entero (0 para terminar):"))

while n !=0:
    n = int(input("dime un numero entero (0 para terminar):"))
    if 0 > n:
        print ("el numero es negativo")
    else:
        suma= n+ suma
        contador= contador + 1
    n = int(input("dime un numero entero (0 para terminar):"))

if contador > 0:
    print(f"la suma es {suma}")
    print(f"la media es {suma/contador}")
#   print(f"la  es {}")