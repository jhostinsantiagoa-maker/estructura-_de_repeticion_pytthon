cantidadnumeros = -1
while cantidadnumeros < 0:
    cantidadnumeros = int(input("ingrese la cantidad de numeros: "))

for num in range(1, cantidadnumeros + 1):
    print(num, " ", num * num, " ", num + num * num)