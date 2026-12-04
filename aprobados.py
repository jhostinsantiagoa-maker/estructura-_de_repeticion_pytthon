cantidadEstudiantes = int(input("Ingrese la cantidad de estudiantes del grupo: "))
contador = 0
aprobados = 0
sumaNotas = 0
while contador < cantidadEstudiantes:
    nota = float(input(f"Ingrese la nota definitiva del estudiante {contador+1}: "))
    sumaNotas = sumaNotas + nota
    if nota >= 3.0:
        aprobados = aprobados + 1
    contador = contador + 1
promedio = sumaNotas / cantidadEstudiantes
print("Cantidad de estudiantes aprobados: ", aprobados)
print("Promedio general del grupo: ", promedio)