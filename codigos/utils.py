# Funciones auxiliares para medir tiempos, generar listas y guardar resultados

import random
import time
import csv

def generar_lista(tamano, minimo=0, maximo=100000):
#   Genera una lista de números aleatorios de tamaño dado
    return [random.randint(minimo, maximo) for _ in range(tamano)]

def medir_tiempo(algoritmo, datos):
#    Mide el tiempo de ejecución de un algoritmo sobre una lista
    inicio = time.time()
    algoritmo(datos)
    fin = time.time()
    return fin - inicio

def guardar_resultados(nombre_archivo, resultados):
    with open(nombre_archivo, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["n", "BubbleSort", "InsertionSort", "MergeSort"])
        for fila in resultados:
            writer.writerow(fila)
    print(f"✅ Resultados guardados en {nombre_archivo}")
