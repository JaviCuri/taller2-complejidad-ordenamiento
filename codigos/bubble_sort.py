#Implementación del algoritmo de ordenamiento Bubble Sort
def bubble_sort(arr):
    """
    Ordena una lista utilizando el método Bubble Sort.
    Complejidad temporal: O(n^2)
    Complejidad espacial: O(1)
    """
    n = len(arr)
    for i in range(n):
        # En cada iteración, el elemento más grande "burbujea" al final
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
