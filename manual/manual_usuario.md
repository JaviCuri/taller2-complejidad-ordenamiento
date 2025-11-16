# Manual de Usuario — Taller 2: Complejidad Algorítmica

## Descripción general
Este proyecto compara el rendimiento de tres algoritmos clásicos de ordenamiento: **Bubble Sort**, **Insertion Sort** y **Merge Sort**.  
El programa genera listas aleatorias de distintos tamaños, ejecuta cada algoritmo y registra sus tiempos de ejecución. También permite generar gráficos comparativos para apoyar el análisis del informe.

## Requisitos
Para ejecutar el proyecto necesitas:

- Python 3.10 o superior (probado en Python 3.11)
- Módulos estándar:
  - `time`
  - `random`
  - `csv`
- Librerías externas:
  - `matplotlib`
  - `pandas`

Instalación de dependencias:

```bash
pip install matplotlib pandas
```

## Ejecución del programa principal
Para realizar las pruebas de rendimiento:

1. Abrir una terminal en la carpeta `codigo/`.
2. Ejecutar:

```bash
python3 comparacion_sort.py
```

Esto mostrará los tiempos de ejecución en pantalla y generará el archivo `resultados.csv`.

## Generación de gráficos
Luego de ejecutar el programa principal:

```bash
python3 graficos_resultados.py
```

Se producirán los siguientes archivos:

- `grafico_comparativo.png`
- `grafico_loglog.png`

Ambos gráficos son utilizados en el informe final.

## Archivos generados

| Archivo                     | Descripción                                      |
|-----------------------------|--------------------------------------------------|
| `resultados.csv`           | Datos obtenidos de los tiempos experimentales    |
| `grafico_comparativo.png`  | Gráfico comparativo de tiempos                   |
| `grafico_loglog.png`       | Gráfico en escala logarítmica                    |

## Estructura recomendada del proyecto

```
Taller2_Complejidad/
│
├── codigo/
│   ├── bubble_sort.py
│   ├── insertion_sort.py
│   ├── merge_sort.py
│   ├── utils.py
│   ├── comparacion_sort.py
│   ├── graficos_resultados.py
│   ├── resultados.csv
│   ├── grafico_comparativo.png
│   └── grafico_loglog.png
│
└── manual/
    └── manual_usuario.md
```

## Notas finales
- El código está organizado de manera modular para facilitar su lectura.
- Todas las pruebas pueden reproducirse en cualquier equipo con Python instalado.
- Los gráficos y resultados generados pueden incorporarse directamente al informe.
