# InnovaCorp - Análisis de Optimización de Utilidades Mediante Derivadas

## Información del Proyecto

| Campo | Detalle |
|---|---|
| **Tema** | Automatización y optimización de utilidades empresariales mediante Cálculo Diferencial |
| **Asignatura** | Cálculo Diferencial |
| **Carrera** | Ingeniería en Informática |
| **Docente** | Jasna Karenina Valenzuela Licanqueo |
| **Integrantes** | Matias Diaz, Aaron Álvarez, Nino Vargas |

---

## Descripción General

La empresa ficticia **InnovaCorp** registra sus ingresos y costos operativos en planillas de Excel. Actualmente toma decisiones financieras de forma manual y sin respaldo matemático. Este proyecto desarrolla un programa en Python que:

1. Extrae datos históricos de ingresos y costos desde un archivo CSV/Excel
2. Modela matemáticamente las funciones de Ingreso I(x) y Costo C(x)
3. Define la función de Utilidad: **U(x) = I(x) - C(x)**
4. Aplica **Cálculo Diferencial** (derivadas) para encontrar el punto de máxima ganancia
5. Genera automáticamente métricas, gráficos y un reporte ejecutivo

---

## Fundamento Matemático

### Funciones modeladas

Para cada producto se ajustan tres polinomios de grado 3 mediante regresión:

- **I(x)**: Función de Ingreso en función de unidades vendidas
- **C(x)**: Función de Costo Total en función de unidades vendidas
- **U(x) = I(x) - C(x)**: Función de Utilidad

### Aplicación de derivadas

1. Se calcula la **primera derivada** de la utilidad: U'(x)
2. Se iguala a cero: **U'(x) = 0** para encontrar los **puntos críticos**
3. Se aplica la **prueba de la segunda derivada**: U''(x) < 0 confirma un **máximo local**
4. El punto donde U''(x) < 0 y U'(x) = 0 es el **nivel óptimo de producción**

### Interpretación económica

- Si U'(x) > 0: la utilidad está creciente → conviene producir más
- Si U'(x) < 0: la utilidad está decreciente → conviene producir menos
- Si U'(x) = 0: se alcanzó el punto de **utilidad máxima**

---

## Datos Ficticios

El archivo `datos/InnovaCorp_Datos_Ficticios.csv` contiene 180 registros con las siguientes características:

| Campo | Descripción |
|---|---|
| Año | 2021 - 2025 (5 años) |
| Mes | 1 - 12 |
| Producto | Producto A, Producto B, Producto C |
| Unidades_Producidas | Cantidad fabricada en el mes |
| Unidades_Vendidas | Cantidad vendida en el mes |
| Precio_Unitario | Precio de venta por unidad |
| Ingreso_Total | Ingreso bruto del mes |
| Costo_Variable_Unitario | Costo variable por unidad |
| Costo_Variable_Total | Costo variable del mes |
| Costo_Fijo | Costo fijo proporcional |
| Costo_Total | Costo fijo + variable |
| Utilidad | Ingreso - Costo Total |
| Margen_Utilidad_Pct | Porcentaje de utilidad sobre ingreso |
| Inventario_Final | Stock no vendido |
| Tasa_Inflacion_Anual_Pct | Inflación aplicada al año |

**Patrones incluidos en los datos:**
- Crecimiento anual del 8%
- Inflación del 4% anual en precios y costos
- Estacionalidad (picos en noviembre-diciembre, baja en enero-febrero)
- Variación aleatoria controlada en demanda, precios y costos

---

## Estructura del Proyecto

```
InnovaCorp_Derivadas/
├── main.py                      # Punto de entrada del programa
├── modelo.py                    # Modelos matemáticos y cálculo de derivadas
├── metricas.py                  # Cálculo de métricas empresariales
├── graficos.py                  # Generación de 10 gráficos PNG
├── reporte.py                   # Generación del reporte de texto
├── requirements.txt             # Dependencias de Python
├── README.md                    # Documentación principal
├── DOC.md                       # Esta documentación detallada
├── datos/
│   └── InnovaCorp_Datos_Ficticios.csv
├── graficos/                    # Gráficos generados automáticamente
│   ├── Producto A_modelos.png
│   ├── Producto A_maximo.png
│   ├── Producto B_modelos.png
│   ├── Producto B_maximo.png
│   ├── Producto C_modelos.png
│   ├── Producto C_maximo.png
│   ├── evolucion_mensual.png
│   ├── estacionalidad.png
│   ├── comparativa_maximos.png
│   └── margen_utilidad.png
├── reportes/
│   └── reporte_analisis.txt     # Reporte ejecutivo completo
└── venv/                        # Entorno virtual de Python
```

---

## Módulos del Proyecto

### main.py - Punto de entrada

Ejecuta el flujo completo del análisis en 5 pasos:
1. Carga los datos desde CSV
2. Ejecuta el análisis de derivadas por producto
3. Calcula métricas empresariales
4. Genera todos los gráficos
5. Genera el reporte ejecutivo

### modelo.py - Modelos matemáticos

| Función | Descripción |
|---|---|
| `cargar_datos(ruta)` | Lee el CSV y prepara el DataFrame |
| `ajustar_modelo(x, y, grado)` | Ajusta un polinomio de grado n usando `np.polyfit` |
| `derivada_simbolica(polinomio)` | Calcula la derivada simbólica con `sympy.diff` |
| `encontrar_maximo(polinomio, rango)` | Busca el máximo usando minimización de `scipy.optimize` |
| `puntos_criticos(derivada, rango)` | Encuentra raíces de la derivada (U'(x) = 0) |
| `clasificar_punto(segunda_derivada, punto)` | Clasifica como MAX/MIN según U''(x) |
| `modelo_utilidad(df_producto)` | Crea los 3 polinomios para un producto |
| `analisis_completo(df, producto)` | Análisis integral de derivadas para un producto |
| `predecir(modelo, unidades)` | Predice un valor usando un modelo |
| `calcular_margen(ingreso, costo)` | Calcula el margen de utilidad porcentual |

### metricas.py - Métricas empresariales

| Función | Descripción |
|---|---|
| `calcular_metricas_producto(datos)` | Métricas financieras y operativas de un producto |
| `calcular_metricas_empresa(datos)` | Métricas agregadas de toda la empresa |
| `formatear_numero(numero)` | Formatea números con separadores de miles |
| `imprimir_resumen(metricas)` | Imprime el resumen en consola |

**Métricas calculadas por producto:**
- Ingreso total, costo total, utilidad total
- Margen bruto y ROI
- Unidades producidas vs vendidas (tasa de venta)
- Precio y costo promedio por unidad
- Promedios mensuales
- Máximos, mínimos y volatilidad

### graficos.py - Generación de gráficos

| Función | Descripción |
|---|---|
| `grafico_modelos()` | 4 paneles: I(x), C(x), U(x) y U'(x) |
| `grafico_maximo()` | Punto óptimo de utilidad máxima marcado |
| `grafico_evolucion_mensual()` | Evolución temporal de I, C y U |
| `grafico_estacionalidad()` | Patrón promedio por mes |
| `grafico_comparativo_maximos()` | Barras comparando utilidad máxima |
| `grafico_margen_utilidad()` | Evolución del margen por producto |

### reporte.py - Generación de reportes

Genera el archivo `reportes/reporte_analisis.txt` con:
- Resumen ejecutivo y metodología
- Resumen financiero de la empresa
- Análisis de derivadas por producto
- Puntos óptimos de cada producto
- Recomendaciones estratégicas

---

## Resultados del Análisis

### Productos más rentables (por utilidad máxima calculada)

| Producto | Unidades Óptimas | Utilidad Máxima | Margen Óptimo |
|---|---|---|---|
| Producto C | 3,439 uds | $5,328,525 | ~21% |
| Producto B | 1,053 uds | $1,568,599 | ~16% |
| Producto A | 1,413 uds | $648,639 | ~6% |

### Métricas de la empresa (5 años)

| Métrica | Valor |
|---|---|
| Ingreso Total | $479,347,598 |
| Costo Total | $442,773,023 |
| Utilidad Total | $36,574,575 |
| Margen Empresa | 7.63% |
| Contribución Producto A | 15.3% |
| Contribución Producto B | 54.61% |
| Contribución Producto C | 30.09% |

---

## Instalación y Ejecución

### Requisitos

- Python 3.8 o superior
- Conexión a internet (para instalar dependencias)

### Pasos

```bash
# 1. Navegar a la carpeta del proyecto
cd ~/Descargas/InnovaCorp_Derivadas

# 2. Crear entorno virtual (si no existe)
python3 -m venv venv

# 3. Activar entorno virtual
source venv/bin/activate

# 4. Instalar dependencias
pip install -r requirements.txt

# 5. Ejecutar el análisis
python main.py
```

### Salida esperada

El programa imprime en consola:
- Progreso de cada paso (1/5 a 5/5)
- Métricas detalladas por producto
- Rutas de los archivos generados
- Recomendación clave (producto más rentable)

Y genera en disco:
- 10 archivos PNG en `graficos/`
- 1 archivo TXT en `reportes/`

---

## Dependencias

| Paquete | Versión | Uso |
|---|---|---|
| numpy | >= 1.24.0 | Cálculos numéricos, polinomios |
| pandas | >= 2.0.0 | Manipulación de datos CSV |
| matplotlib | >= 3.7.0 | Generación de gráficos |
| scipy | >= 1.10.0 | Optimización y búsqueda de raíces |
| sympy | >= 1.12.0 | Derivadas simbólicas |

---

## Modificar el Proyecto

### Cambiar los datos de entrada

Reemplazar el archivo `datos/InnovaCorp_Datos_Ficticios.csv` con datos reales. El CSV debe mantener las mismas columnas:
`Año, Mes, Producto, Unidades_Producidas, Unidades_Vendidas, Precio_Unitario, Ingreso_Total, Costo_Variable_Unitario, Costo_Variable_Total, Costo_Fijo, Costo_Total, Utilidad, Margen_Utilidad_Pct, Inventario_Final, Tasa_Inflacion_Anual_Pct`

### Ajustar el grado del polinomio

En `modelo.py`, cambiar el parámetro `grado=3` en la función `modelo_utilidad()`:
```python
ingreso_poly, _ = ajustar_modelo(x, y, grado=4)  # Cambiar a grado 4
```

### Agregar más productos

Los datos del CSV pueden incluir más productos. El código detecta automáticamente los productos únicos en la columna `Producto`.

### Cambiar el rango de búsqueda

En `modelo.py`, modificar los rangos en `analisis_completo()`:
```python
x_max, util_max = encontrar_maximo(modelos['utilidad'], 
                                    rango=(0, 5000))  # Rango personalizado
```
