import os
from datetime import datetime


def formato_peso(valor):
    """Formatea un número como peso chileno."""
    if abs(valor) >= 1_000_000:
        return f'${valor/1_000_000:,.1f}M'
    elif abs(valor) >= 1_000:
        return f'${valor/1_000:,.0f}K'
    return f'${valor:,.0f}'


def generar_reporte_texto(metricas, resultados, carpeta_salida):
    """Genera un reporte en formato texto."""
    lineas = []
    lineas.append('=' * 80)
    lineas.append('  REPORTE DE ANÁLISIS MATEMÁTICO - OPTIMIZACIÓN DE UTILIDADES')
    lineas.append('  Mediante Aplicación de Cálculo Diferencial (Derivadas)')
    lineas.append('=' * 80)
    lineas.append('')
    lineas.append(f'  Empresa: {metricas["empresa"]}')
    lineas.append(f'  Período analizado: {metricas["periodo"]}')
    lineas.append(f'  Total de meses: {metricas["total_meses"]}')
    lineas.append(f'  Fecha del reporte: {datetime.now().strftime("%d/%m/%Y %H:%M")}')
    lineas.append('')
    
    # Resumen ejecutivo
    lineas.append('─' * 80)
    lineas.append('  RESUMEN EJECUTIVO')
    lineas.append('─' * 80)
    lineas.append('')
    lineas.append('  Este informe presenta el análisis de optimización de utilidades de InnovaCorp,')
    lineas.append('  aplicando Cálculo Diferencial para determinar el nivel óptimo de producción')
    lineas.append('  y ventas que maximiza la rentabilidad de la empresa.')
    lineas.append('')
    lineas.append('  METODOLOGÍA:')
    lineas.append('  1. Se modelaron las funciones de Ingreso I(x) y Costo C(x) mediante regresión')
    lineas.append('     polinómica de grado 3.')
    lineas.append('  2. Se definió la función de Utilidad: U(x) = I(x) - C(x)')
    lineas.append('  3. Se calculó la primera derivada U\'(x) y se igualó a cero para encontrar')
    lineas.append('     los puntos críticos (máximos y mínimos).')
    lineas.append('  4. Se aplicó la prueba de la segunda derivada para confirmar que el punto')
    lineas.append('     crítico corresponde a un máximo local.')
    lineas.append('')
    
    # Resumen financiero
    lineas.append('─' * 80)
    lineas.append('  RESUMEN FINANCIERO DE LA EMPRESA')
    lineas.append('─' * 80)
    lineas.append('')
    resumen = metricas['resumen_general']
    lineas.append(f'  Ingreso Total:      ${formato_peso(resumen["ingreso_total"]):>15}')
    lineas.append(f'  Costo Total:        ${formato_peso(resumen["costo_total"]):>15}')
    lineas.append(f'  Utilidad Total:     ${formato_peso(resumen["utilidad_total"]):>15}')
    lineas.append(f'  Margen de Utilidad: {resumen["margen_empresa_pct"]:>14}%')
    lineas.append('')
    
    # Análisis por producto
    lineas.append('─' * 80)
    lineas.append('  ANÁLISIS DE DERIVADAS POR PRODUCTO')
    lineas.append('─' * 80)
    
    for r in resultados:
        prod = r['producto']
        m = metricas['metricas_por_producto'][prod]
        maximo = r['maximo']
        
        lineas.append('')
        lineas.append(f'  ▶ {prod.upper()}')
        lineas.append(f'    {"─" * 60}')
        
        # Funciones modeladas
        lineas.append(f'    Funciones modeladas (regresión polinómica grado 3):')
        lineas.append(f'      I(x) = Ingreso en función de unidades vendidas')
        lineas.append(f'      C(x) = Costo total en función de unidades vendidas')
        lineas.append(f'      U(x) = I(x) - C(x) = Función de Utilidad')
        lineas.append('')
        
        # Resultado de derivadas
        lineas.append(f'    Aplicación de derivadas:')
        lineas.append(f'      U\'(x) = 0 → Puntos críticos encontrados')
        
        if r['puntos_criticos']:
            for i, pc in enumerate(r['puntos_criticos']):
                tipo = 'MÁXIMO' if pc['tipo'] == 'MAX' else 'MÍNIMO'
                lineas.append(f'      Punto crítico {i+1}: x = {pc["punto"]:.1f} unidades → {tipo}')
                lineas.append(f'        U({pc["punto"]:.1f}) = ${formato_peso(pc["utilidad"])}')
        
        lineas.append('')
        
        # Punto óptimo
        lineas.append(f'    ★ PUNTO ÓPTIMO DE UTILIDAD MÁXIMA:')
        lineas.append(f'      Unidades a producir/vender: {maximo["unidades"]:.0f} unidades')
        lineas.append(f'      Utilidad máxima proyectada: ${formato_peso(maximo["utilidad"])}')
        lineas.append(f'      Ingreso en este punto:      ${formato_peso(maximo["ingreso"])}')
        lineas.append(f'      Costo en este punto:        ${formato_peso(maximo["costo"])}')
        
        margen_optimo = ((maximo['utilidad'] / maximo['ingreso']) * 100) if maximo['ingreso'] > 0 else 0
        lineas.append(f'      Margen de utilidad óptimo:  {margen_optimo:.1f}%')
        lineas.append('')
        
        # Métricas operativas
        lineas.append(f'    Métricas operativas actuales (promedio mensual):')
        lineas.append(f'      Unidades vendidas:  {m["promedios_mensuales"]["unidades_vendidas_mensual"]:,} uds/mes')
        lineas.append(f'      Ingreso mensual:    ${formato_peso(m["promedios_mensuales"]["ingreso_mensual"])}')
        lineas.append(f'      Utilidad mensual:   ${formato_peso(m["promedios_mensuales"]["utilidad_mensual"])}')
        lineas.append(f'      Precio promedio:    ${formato_peso(m["metricas_operativas"]["precio_promedio_venta"])}')
        lineas.append(f'      Margen actual:      {m["resumen_financiero"]["margen_bruto_pct"]}%')
        lineas.append(f'      ROI:                {m["resumen_financiero"]["roi_pct"]}%')
    
    # Recomendaciones
    lineas.append('')
    lineas.append('─' * 80)
    lineas.append('  RECOMENDACIONES ESTRATÉGICAS')
    lineas.append('─' * 80)
    lineas.append('')
    
    # Encontrar el mejor producto
    mejor = max(resultados, key=lambda x: x['maximo']['utilidad'])
    lineas.append(f'  1. PRODUCTO MÁS RENTABLE: {mejor["producto"]}')
    lineas.append(f'     Se recomienda priorizar la producción de {mejor["producto"]},')
    lineas.append(f'     alcanzando una utilidad máxima de ${formato_peso(mejor["maximo"]["utilidad"])}')
    lineas.append(f'     con {mejor["maximo"]["unidades"]:.0f} unidades.')
    lineas.append('')
    
    lineas.append('  2. OPTIMIZACIÓN DE PRODUCCIÓN:')
    lineas.append('     Ajustar los niveles de producción según los puntos óptimos calculados')
    lineas.append('     para cada producto, maximizando la utilidad marginal.')
    lineas.append('')
    
    lineas.append('  3. ANÁLISIS ESTACIONAL:')
    lineas.append('     Los datos muestran variaciones estacionales significativas.')
    lineas.append('     Se recomienda aumentar la producción en los meses de alta demanda')
    lineas.append('     (octubre-diciembre) y reducir en meses de baja (enero-marzo).')
    lineas.append('')
    
    lineas.append('  4. CONTROL DE COSTOS:')
    lineas.append('     Monitorear la relación entre costos fijos y variables para mantener')
    lineas.append('     la rentabilidad en el nivel óptimo calculado.')
    
    # Pie
    lineas.append('')
    lineas.append('─' * 80)
    lineas.append('  ARCHIVOS GENERADOS')
    lineas.append('─' * 80)
    lineas.append('')
    lineas.append('  • Datos de entrada: InnovaCorp_Datos_Ficticios.csv')
    lineas.append('  • Gráficos: carpeta graficos/')
    lineas.append('  • Este reporte: reportes/reporte_analisis.txt')
    lineas.append('')
    lineas.append('=' * 80)
    lineas.append('  Generado por el sistema de análisis de InnovaCorp')
    lineas.append('  Cálculo Diferencial - Proyección de Utilidades Mediante Derivadas')
    lineas.append('=' * 80)
    
    texto = '\n'.join(lineas)
    
    # Guardar reporte
    ruta = os.path.join(carpeta_salida, 'reporte_analisis.txt')
    with open(ruta, 'w', encoding='utf-8') as f:
        f.write(texto)
    
    return ruta, texto
