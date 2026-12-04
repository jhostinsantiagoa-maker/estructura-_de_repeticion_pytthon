cantidadterminos = int(input("ingrese la cantidad de terminos a generar: "))
termino = 1
contadornumeros = 1
print(termino)
while True:
    termino = termino + 2
    contadornumeros = contadornumeros + 1
    print(termino)

    if contadornumeros >= cantidadterminos:
        break