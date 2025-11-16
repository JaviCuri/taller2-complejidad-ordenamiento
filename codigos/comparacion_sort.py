# Script principal para comparar Bubble Sort, Insertion Sort y Merge Sort
from bubble_sort import bubble_sort
from insertion_sort import insertion_sort
from merge_sort import merge_sort
from utils import generar_lista, medir_tiempo, guardar_resultados

# Tamaños de entrada a probar
TAMANOS = [1000, 5000, 10000, 20000]

def main():
    resultados = []

    print("====================================")
    print("  COMPARACIÓN DE ALGORITMOS DE ORDENAMIENTO")
    print("====================================")

    for n in TAMANOS:
        base = generar_lista(n)
        print(f"\n Tamaño de lista: {n}")


        t_bubble = medir_tiempo(bubble_sort, base.copy())
        print(f"Bubble Sort     → {t_bubble:.4f} s")

        t_insertion = medir_tiempo(insertion_sort, base.copy())
        print(f"Insertion Sort  → {t_insertion:.4f} s")

        t_merge = medir_tiempo(merge_sort, base.copy())
        print(f"Merge Sort      → {t_merge:.4f} s")

        resultados.append([n, t_bubble, t_insertion, t_merge])

    guardar_resultados("resultados.csv", resultados)

if __name__ == "__main__":
    main()
