numero = int(input("Digite un numero entero positivo: "))
temporal = numero
cantidadCifras = 0
while temporal > 0:
    temporal = temporal // 10
    cantidadCifras = cantidadCifras + 1

temporal = numero
suma = 0
while temporal > 0:
    digito = temporal % 10
    suma = suma + (digito ** cantidadCifras)
    temporal = temporal // 10

if suma == numero:
    print(numero, " SI es un numero de Armstrong")
else:
    print(numero, " NO es un numero de Armstrong")