from statistics import median, mode, stdev

def datos_estudiantes():
    print("\tFUNCIONES DE ENTRADA")
    nombre_estudiante = input("Ingrese nombre de estudiante: ")
    nota_1 = float(input("Ingrese primera nota: " ))
    nota_2 = float(input("Ingrese segunda nota: " ))
    nota_3 = float(input("Ingrese tercera nota: "))
    if nota_1 < 1.0 or nota_1 > 7.0:
        print("Nota 1 inválida")
    else: 
        print("Nota 1 válida")

    if nota_2 < 1.0 or nota_2 > 7.0:
        print("Nota 2 inválida.")
    else: 
        print("Nota 2 válida.")
    if nota_3 < 1.0 or nota_3 > 7.0 : 
        print("Nota 3 inválida.")
    else: 
        print("Nota 3 válida.")
    return nombre_estudiante, nota_1, nota_2, nota_3

nombre_estudiante, nota_1, nota_2, nota_3 = datos_estudiantes()

#FUNCIONES DE CÁLCULO
def promedio_notas (nota_1, nota_2, nota_3):
    promedio = (nota_1 + nota_2 + nota_3)/3
    return promedio
promedio = promedio_notas(nota_1, nota_2, nota_3)

def estado(promedio):
  #Aprobado (promedio >= 4.0)
    #Reprobado (promedio < 4.0)
    if promedio >= 4.0:
        return("Aprobado")
    else:
        return("Reprobado")
    
estado = estado(promedio)

#MÓDULO STATISTICS

def estadística (nota_1, nota_2, nota_3):
    mediana = median([nota_1, nota_2, nota_3])
    moda = mode([nota_1, nota_2, nota_3])
    desviación_estándar = stdev([nota_1, nota_2, nota_3])
    return mediana, moda, desviación_estándar
mediana, moda, desviación_estándar = estadística (nota_1, nota_2, nota_3)

def resultados(nombre_estudiante, nota_1, nota_2, nota_3, promedio, estado, mediana, moda, desviación_estándar):
    print("\tRESULTADOS")
    print(f"Estudiante: {nombre_estudiante}")
    print(f"Nota 1: {nota_1:.1f}")
    print(f"Nota 2: {nota_2:.1f}")
    print(f"Nota 3: {nota_3:.1f}")
    print(f"Promedio: {promedio:.1f}")
    print(f"Estado: {estado}")
    print(f"Mediana: {mediana:.1f}")
    print(f"Moda: {moda:.1f}")
    print(f"Desviación estándar: {desviación_estándar:.1f}")

resultados(nombre_estudiante, nota_1, nota_2, nota_3, promedio, estado, mediana, moda, desviación_estándar)