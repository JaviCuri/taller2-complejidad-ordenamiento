# Genera gráficas comparativas de los tiempos

import pandas as pd
import matplotlib.pyplot as plt

data = pd.read_csv("resultados.csv")

n = data["n"]
bubble = data["BubbleSort"]
insertion = data["InsertionSort"]
merge = data["MergeSort"]


# Gráfico 1: Todos los algoritmos
plt.figure(figsize=(8, 5))
plt.plot(n, bubble, marker="o", label="Bubble Sort")
plt.plot(n, insertion, marker="o", label="Insertion Sort")
plt.plot(n, merge, marker="o", label="Merge Sort")
plt.xlabel("Tamaño de la lista (n)")
plt.ylabel("Tiempo de ejecución (s)")
plt.title("Comparación de tiempos de ordenamiento")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.savefig("grafico_comparativo.png", dpi=300)
plt.show()

# Gráfico 2: Escala logarítmica
plt.figure(figsize=(8, 5))
plt.plot(n, bubble, marker="o", label="Bubble Sort")
plt.plot(n, insertion, marker="o", label="Insertion Sort")
plt.plot(n, merge, marker="o", label="Merge Sort")
plt.xscale("log")
plt.yscale("log")
plt.xlabel("Tamaño de la lista (log n)")
plt.ylabel("Tiempo de ejecución (log s)")
plt.title("Comparación en escala logarítmica (log-log)")
plt.legend()
plt.grid(True, which="both")
plt.tight_layout()
plt.savefig("grafico_loglog.png", dpi=300)
plt.show()
