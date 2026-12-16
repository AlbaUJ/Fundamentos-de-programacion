nombre = input("dime tu nombre completo: ")
fecha = input("dime tu fecha de nacimiento (dd/mm/aaaa): ")
correo = input("dime tu correo: ")

correo = correo.split("@")

print(nombre.title())
print(correo[0] + "@instituto.es")
print(fecha.split("/")[0])
print(fecha.split("/")[1])
print(fecha.split("/")[2])