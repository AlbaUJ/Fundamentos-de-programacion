mes = int(input("Dime el numero de mes (1-12)"))
año = int(input("Dime el año:"))

if mes == 4 or mes == 6 or mes == 9 or mes == 11:
    print(f"El mes {mes} del año {año} tiene 30 dias")
elif mes == 2:
    if año % 4 == 0 and año % 100==0 and año%400==0:
        print(f"el mes {mes} del año {año} tiene 29 dias")
    else: 
        print(f"el mes {mes} del año {año} tiene 29 dias")
elif mes == 1 or mes == 3 or mes == 5 or mes == 7 or mes == 8 or mes == 10 or mes == 12:
    print(f"el mes {mes} del año {año} tiene 29 dias")

if mes <1 or mes > 12: 
    print("el mes debe estar entre 1 o 12")
