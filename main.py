#!/usr/bin/env python3
"""
InnovaCorp - Análisis de Optimización de Utilidades
 Mediante Aplicación de Cálculo Diferencial (Derivadas)

Proyecto de Calculo Diferencial
Integrantes: Matias Diaz, Aaron Álvarez, Nino Vargas
"""

import os
import sys

# Configurar rutas
DIRECTORIO = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, DIRECTORIO)

from modelo import cargar_datos, analisis_completo
from metricas import calcular_metricas_empresa, imprimir_resumen
from graficos import generar_todos_graficos
from reporte import generar_reporte_texto


def main():
    print('=' * 60)
    print('  InnovaCorp - Análisis de Optimización de Utilidades')
    print('  Mediante Cálculo Diferencial (Derivadas)')
    print('=' * 60)
    print()
    
    # Rutas
    ruta_datos = os.path.join(DIRECTORIO, 'datos', 'InnovaCorp_Datos_Ficticios.csv')
    carpeta_graficos = os.path.join(DIRECTORIO, 'graficos')
    carpeta_reportes = os.path.join(DIRECTORIO, 'reportes')
    
    # Verificar que existen los archivos
    if not os.path.exists(ruta_datos):
        print(f'ERROR: No se encontro el archivo de datos: {ruta_datos}')
        return
    
    # Paso 1: Cargar datos
    print('[1/5] Cargando datos...')
    df = cargar_datos(ruta_datos)
    print(f'      Cargados {len(df)} registros de {df["Producto"].nunique()} productos')
    print()
    
    # Paso 2: Analisis de derivadas por producto
    print('[2/5] Realizando analisis de derivadas...')
    productos = df['Producto'].unique()
    resultados = []
    
    for prod in productos:
        print(f'      Analizando {prod}...')
        resultado = analisis_completo(df, prod)
        resultados.append(resultado)
        
        maximo = resultado['maximo']
        print(f'        → Maximo encontrado: {maximo["unidades"]:.0f} unidades')
        print(f'        → Utilidad maxima: ${maximo["utilidad"]:,.0f}')
    print()
    
    # Paso 3: Calcular metricas
    print('[3/5] Calculando metricas empresariales...')
    metricas = calcular_metricas_empresa(df)
    imprimir_resumen(metricas)
    print()
    
    # Paso 4: Generar graficos
    print('[4/5] Generando graficos...')
    rutas_graficos = generar_todos_graficos(resultados, df, carpeta_graficos)
    print(f'      Generados {len(rutas_graficos)} graficos en: {carpeta_graficos}')
    print()
    
    # Paso 5: Generar reporte
    print('[5/5] Generando reporte...')
    ruta_reporte, texto_reporte = generar_reporte_texto(metricas, resultados, carpeta_reportes)
    print(f'      Reporte guardado en: {ruta_reporte}')
    print()
    
    # Resumen final
    print('=' * 60)
    print('  PROCESO COMPLETADO EXITOSAMENTE')
    print('=' * 60)
    print()
    print('  Archivos generados:')
    print(f'    📁 datos/                → Datos de entrada')
    print(f'    📁 graficos/             → {len(rutas_graficos)} graficos PNG')
    print(f'    📁 reportes/             → Reporte de analisis')
    print()
    print('  Graficos generados:')
    for ruta in rutas_graficos:
        nombre = os.path.basename(ruta)
        print(f'    📊 {nombre}')
    print()
    
    # Mostrar recomendaciones clave
    mejor = max(resultados, key=lambda x: x['maximo']['utilidad'])
    print('  RECOMENDACION CLAVE:')
    print(f'    Producto mas rentable: {mejor["producto"]}')
    print(f'    Unidades optimas: {mejor["maximo"]["unidades"]:.0f}')
    print(f'    Utilidad maxima: ${mejor["maximo"]["utilidad"]:,.0f}')
    print()
    
    return resultados, metricas


if __name__ == '__main__':
    main()
