# Taller 2 — Complejidad Algorítmica  
**Autor:** Javier Curipán  
**Ramo:** INFO1148 — Teoría de la Computación  
**Semestre:** II - 2025  

---

## 📘 Descripción del proyecto
Este proyecto corresponde al Taller 2 del curso *Teoría de la Computación* y tiene como objetivo analizar la eficiencia de tres algoritmos clásicos de ordenamiento:

- **Bubble Sort**  
- **Insertion Sort**  
- **Merge Sort**

El análisis incluye:
- Revisión teórica de sus complejidades temporales y espaciales.  
- Ejecución de pruebas experimentales en Python.  
- Comparación de tiempos con distintos tamaños de entrada.  
- Generación de gráficas que evidencian el comportamiento de cada algoritmo.

---

## 📁 Estructura del proyecto

```
Taller2_Complejidad/
│
├── README.md
│
├── informe/
│   ├── main.tex
│   ├── main.pdf
│   └── imagenes/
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
├── manual/
│   └── manual_usuario.md
│
└── bitacora/
    └── bitacora_taller2.pdf
```

---

## ▶️ Ejecución del proyecto

### 1. Pruebas de rendimiento
Dentro de la carpeta `codigo/`, ejecutar:

```bash
python3 comparacion_sort.py
```

Esto generará:
- Tiempos de ejecución impresos en consola.
- Archivo `resultados.csv` con los valores registrados.

---

### 2. Generación de gráficos
Luego ejecutar:

```bash
python3 graficos_resultados.py
```

Esto producirá:
- `grafico_comparativo.png`
- `grafico_loglog.png`

Ambos se utilizan en la sección de resultados del informe.

---

## 🧩 Requisitos

- Python 3.10 o superior  
- Librerías externas:
  - `matplotlib`
  - `pandas`

Instalación:

```bash
pip install matplotlib pandas
```

---

## 📊 Resultados esperados

Los tiempos obtenidos confirman:
- Crecimiento cuadrático de Bubble Sort e Insertion Sort.  
- Crecimiento logarítmico-lineal de Merge Sort.  

Estos resultados coinciden con el análisis teórico desarrollado en el informe.

---

## 📄 Documentación adicional
- **Manual del usuario:** `manual/manual_usuario.md`  
- **Bitácora del trabajo:** `bitacora/bitacora_taller2.pdf`  
- **Informe completo:** `informe/main.pdf`  

---

## ✔️ Estado del proyecto
**100% completo**  
Incluye análisis teórico, implementación, pruebas, gráficos, informe y documentación.

---

## ✉️ Autor
Javier Curipán  
Correo: `jcuripan2022@alu.uct.cl`
