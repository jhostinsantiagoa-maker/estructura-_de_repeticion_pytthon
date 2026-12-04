num = int(input("ingrese el numero para el factorial: "))
if num < 0:
    print("no se puede calcular el factorial")
else:
    factorial = 1
    inferiores = 1
    while inferiores <= num:
        factorial = factorial * inferiores
        inferiores = inferiores + 1
    print("factorial de ", num, " es:", factorial)