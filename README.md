# 🏦 Credit Risk EDA & Data Cleaning

## 📊 Business Overview
Este proyecto realiza un Análisis Exploratorio de Datos (EDA) y limpieza exhaustiva sobre un portafolio de créditos bancarios[cite: 2]. El objetivo es identificar los factores clave que incrementan el riesgo de impago (default), proporcionando insights basados en datos para optimizar la toma de decisiones en la originación de crédito.

## 🛠️ Tecnologías y Herramientas
* **Lenguaje:** Python[cite: 2]
* **Librerías:** Pandas, NumPy, Matplotlib, Seaborn[cite: 2]
* **Entorno:** Visual Studio Code

## 🧹 Proceso de Limpieza de Datos (Data Cleaning)
* **Manejo de Valores Nulos:** Imputación de datos faltantes en variables clave utilizando la mediana o la moda agrupada[cite: 2].
* **Tratamiento de Outliers:** Identificación de valores atípicos mediante el Rango Intercuartílico (IQR) y aplicación de técnicas de *Capping* y *Flagging* para no perder información crítica del cliente[cite: 2].
* **Transformación de Variables:** Mapeo de variables categóricas de niveles de ahorro y segmentación (*Binning*) de variables continuas como la edad[cite: 2].

## 📈 Hallazgos Principales

### 1. Mapa de Relaciones: Matriz de Correlación
<img width="1720" height="1046" alt="image" src="https://github.com/user-attachments/assets/31465120-085e-47e1-a2d6-de9e5962d1f0" />

El análisis de correlación de Pearson nos permite identificar de un vistazo las variables más interconectadas del portafolio[cite: 2]:
* Se destaca una fuerte correlación positiva entre el monto del préstamo y el plazo del mismo[cite: 2].
* El factor tiempo (duración del préstamo) muestra un coeficiente de 0.21 frente al default, indicando que es un factor de riesgo más pesado que el monto absoluto por sí solo[cite: 2].

### 2. Relación Monto vs. Plazo
<img width="1148" height="684" alt="image" src="https://github.com/user-attachments/assets/7fbb70fe-11d3-4cf6-b849-3b05e4b3aa46" />


Al segmentar los datos, se observa claramente una pendiente positiva (0.65) entre el monto y la duración[cite: 2]. Los casos de impago (default) tienden a concentrarse en plazos mayores a 30-40 meses, lo que confirma visualmente que el horizonte temporal es crítico para el riesgo[cite: 2].

### 3. Tasa de Default por Propósito del Crédito
<img width="1224" height="654" alt="image" src="https://github.com/user-attachments/assets/482279fc-5ba2-4f39-a6cc-09fb20a534f3" />


El análisis multivariado a través de barras apiladas revela que los créditos destinados a educación o *retraining* presentan altas tasas de cumplimiento, mientras que los préstamos para autos usados, radios/TV y reparaciones muestran un riesgo de impago significativamente mayor[cite: 2].

## 🚀 Cómo ejecutar este proyecto
1. Clona este repositorio: `git clone https://github.com/EduGlzEst/Credit-Risk-EDA-Python.git`
2. Instala las dependencias necesarias (`pandas`, `matplotlib`, `seaborn`).
3. Ejecuta el script `.py` en tu entorno local.
