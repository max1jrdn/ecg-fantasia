# Caracterización comparativa de ECG en jóvenes y adultos mayores

Estudio de procesamiento digital de señales sobre la **base Fantasia de PhysioNet**:
caracterización de la base, análisis de muestreo y aliasing, resolución espectral,
densidad espectral de potencia, filtrado IIR, análisis por ventanas, detección de
complejos R y reducción de dimensionalidad por PCA.

Ingeniería Civil Biomédica, Universidad de Valparaíso.

---

## Tabla de contenidos

- [La base de datos](#la-base-de-datos)
- [Contenido del análisis](#contenido-del-análisis)
- [Hallazgos](#hallazgos)
- [Instalación y uso](#instalación-y-uso)
- [Estructura del repositorio](#estructura-del-repositorio)
- [Limitaciones](#limitaciones)
- [Referencias](#referencias)

---

## La base de datos

[Fantasia Database](https://physionet.org/content/fantasia/1.0.0/) contiene 40
registros fisiológicos de larga duración:

| | |
|---|---|
| Sujetos | 20 jóvenes (21–34 años) y 20 adultos mayores (68–85 años) |
| Distribución por sexo | 20 mujeres, 20 hombres |
| Duración | ≈ 2 horas por sujeto (103,9 a 122,0 min) |
| Canales | 20 registros con RESP + ECG; 20 con RESP + ECG + BP |
| Frecuencia de muestreo | 250 Hz en la mayoría, con al menos un registro a 333 Hz |

Los parámetros anteriores **no se tomaron de la documentación**: se extraen en el
notebook directamente de los archivos de encabezado `.hea`, lo que permitió detectar
la inconsistencia de frecuencia de muestreo que la descripción general de la base no
hace evidente.

---

## Contenido del análisis

| Sección | Tema | Herramientas |
|---|---|---|
| 1 | Caracterización automática de los 40 registros | `wfdb`, parsing de `.hea` |
| 2 | Muestreo, remuestreo y aliasing | `scipy.signal.resample`, FFT |
| 3 | Resolución espectral y zero-padding | `rfft`, `rfftfreq` |
| 4 | Densidad espectral de potencia | método de Welch |
| 5 | Filtrado en la banda de interés | IIR Butterworth |
| 6 | Descriptores temporales por ventana | media, varianza, mediana, kurtosis |
| 7 | Energía por ventana y detección de complejos R | umbral + período refractario |
| 8 | Matriz de características y PCA | `StandardScaler`, `PCA` |

---

## Hallazgos

**La base no es homogénea en frecuencia de muestreo.** La mayoría de los registros
está a 250 Hz, pero existe al menos uno a 333 Hz. Cualquier comparación espectral
entre sujetos debe controlar esto, porque de lo contrario los ejes de frecuencia de
dos espectros no son directamente comparables.

**El aliasing se demuestra experimentalmente, no se asume.** El análisis remuestrea
la misma señal a 125 Hz (cumpliendo Nyquist) y a 50 Hz (violándolo a propósito,
tomando $f_s = f_{max}$). A 125 Hz el espectro se conserva en la banda de interés con
la mitad de los datos; a 50 Hz el espectro queda truncado en 25 Hz y la energía entre
25 y 50 Hz se pliega sobre las frecuencias bajas, deformando visiblemente el complejo
QRS en el dominio del tiempo.

**El zero-padding interpola, no resuelve.** La resolución espectral está fijada por la
duración del segmento,

$$\Delta f = \frac{f_s}{N}$$

de modo que agregar ceros aumenta la densidad de puntos del espectro y suaviza su
apariencia, pero no agrega información ni separa componentes que el segmento original
no podía distinguir. El notebook muestra ambos espectros superpuestos para dejarlo
explícito.

**La detección de complejos R es coherente con la fisiología.** Sobre 20 s de señal
filtrada se detectaron 22 complejos R, con intervalos RR consistentes con un ritmo
sinusal normal.

**El PCA agrupa ventanas, no sujetos.** Las dos primeras componentes principales
concentran la mayor parte de la varianza de las 7 características extraídas. La
agrupación observada refleja similitud estadística entre ventanas temporales y
**no representa diagnósticos ni condiciones clínicas**: esa distinción está declarada
explícitamente en el análisis.

---

## Instalación y uso

```bash
git clone https://github.com/max1jrdn/ecg-fantasia.git
cd ecg-fantasia

python -m venv env
source env/bin/activate        # Windows: env\Scripts\activate
pip install -r requirements.txt
```

### Obtener los datos

Los registros ocupan del orden de 1 GB y **no están versionados** en el repositorio.
Para descargarlos:

```bash
python scripts/descargar_datos.py
```

Alternativamente se puede bajar el archivo manualmente desde
[PhysioNet](https://physionet.org/content/fantasia/1.0.0/) y dejarlo en la raíz del
repositorio como `fantasia-database-1.0.0.zip`.

### Ejecutar

```bash
jupyter notebook notebooks/ecg-fantasia-analisis.ipynb
```

El notebook se publica **con las salidas ejecutadas**, de modo que los gráficos y las
tablas pueden revisarse directamente en GitHub sin descargar los datos.

---

## Estructura del repositorio

```
ecg-fantasia/
├── notebooks/
│   └── ecg-fantasia-analisis.ipynb    Análisis completo
├── scripts/
│   └── descargar_datos.py             Descarga la base desde PhysioNet
├── requirements.txt
└── README.md
```

---

## Limitaciones

- El análisis detallado se desarrolla sobre un sujeto representativo (`f1y03`) y
  segmentos acotados, no sobre los 40 registros completos. La caracterización de la
  sección 1 sí cubre la base entera.
- Los grupos etarios no se contrastaron con una prueba de hipótesis formal; el
  trabajo es descriptivo y exploratorio.
- La detección de complejos R usa un criterio de umbral con período refractario, no un
  algoritmo validado tipo Pan-Tompkins.
- **Ningún resultado de este repositorio tiene valor diagnóstico.**

---

## Referencias

Los datos provienen de la Fantasia Database de PhysioNet. Las referencias
bibliográficas completas, incluidas las recomendaciones de estandarización e
interpretación del electrocardiograma, están en la sección final del notebook.

---

## Stack

`Python 3.11` · `wfdb` · `NumPy` · `SciPy` · `pandas` · `Matplotlib` ·
`scikit-learn` · `Jupyter`
