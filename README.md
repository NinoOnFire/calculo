# InnovaCorp - Análisis de Optimización de Utilidades Mediante Derivadas

**Proyecto de Cálculo Diferencial**  
Integrantes: Matias Diaz, Aaron Álvarez, Nino Vargas  
Docente: Jasna Karenina Valenzuela Licanqueo  
Carrera: Ingeniería en Informática

---

## Ejecución rápida

```bash
cd ~/Descargas/InnovaCorp_Derivadas
source venv/bin/activate
python main.py
```

## Requisitos

- Python 3.8+
- Dependencias instaladas automáticamente con `pip install -r requirements.txt`

## Estructura

```
InnovaCorp_Derivadas/
├── main.py              # Punto de entrada
├── modelo.py            # Modelos matemáticos y derivadas
├── metricas.py          # Métricas empresariales
├── graficos.py          # Generación de gráficos (10 PNG)
├── reporte.py           # Reporte ejecutivo
├── requirements.txt     # Dependencias
├── README.md            # Este archivo
├── DOC.md               # Documentación detallada
├── datos/               # Datos de entrada (CSV)
├── graficos/            # Gráficos generados
├── reportes/            # Reporte de análisis
└── venv/                # Entorno virtual
```

## Resultados

Al ejecutar `python main.py` se generan:

- **10 gráficos PNG** en `graficos/` (modelos, puntos óptimos, evolución, estacionalidad, comparativa, márgenes)
- **1 reporte TXT** en `reportes/reporte_analisis.txt`

## Documentación

Ver [DOC.md](DOC.md) para documentación completa del proyecto, incluyendo fundamentos matemáticos, estructura de módulos, instrucciones de uso y guía de modificación.
