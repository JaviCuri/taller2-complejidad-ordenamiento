# Implementación del algoritmo de ordenamiento Insertion Sort
#    Ordena una lista utilizando el método Insertion Sort:
#    Complejidad temporal: O(n^2)
#    Complejidad espacial: O(1)

def insertion_sort(arr):
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        # Desplaza los elementos mayores hacia la derecha
        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key
