import numpy as np
import pandas as pd


def calcular_metricas_producto(datos_producto):
    """Calcula métricas detalladas para un producto."""
    prod = datos_producto['Producto'].iloc[0]
    
    ingreso_total = datos_producto['Ingreso_Total'].sum()
    costo_total = datos_producto['Costo_Total'].sum()
    utilidad_total = datos_producto['Utilidad'].sum()
    
    unidades_producidas = datos_producto['Unidades_Producidas'].sum()
    unidades_vendidas = datos_producto['Unidades_Vendidas'].sum()
    
    # Métricas financieras
    margen_bruto = ((ingreso_total - costo_total) / ingreso_total * 100) if ingreso_total > 0 else 0
    roi = (utilidad_total / costo_total * 100) if costo_total > 0 else 0
    
    # Métricas operativas
    tasa_venta = (unidades_vendidas / unidades_producidas * 100) if unidades_producidas > 0 else 0
    rotacion_inventario = unidades_vendidas / datos_producto['Inventario_Final'].mean() if datos_producto['Inventario_Final'].mean() > 0 else 0
    
    # Promedios mensuales
    meses = len(datos_producto)
    ingreso_mensual = ingreso_total / meses
    costo_mensual = costo_total / meses
    utilidad_mensual = utilidad_total / meses
    unidades_vendidas_mensual = unidades_vendidas / meses
    
    # Precio promedio de venta
    precio_promedio = ingreso_total / unidades_vendidas if unidades_vendidas > 0 else 0
    
    # Costo promedio por unidad
    costo_unitario_promedio = costo_total / unidades_vendidas if unidades_vendidas > 0 else 0
    
    # Utilidad por unidad
    utilidad_por_unidad = utilidad_total / unidades_vendidas if unidades_vendidas > 0 else 0
    
    # Máximos y mínimos mensuales
    utilidad_max_mensual = datos_producto['Utilidad'].max()
    utilidad_min_mensual = datos_producto['Utilidad'].min()
    utilidad_prom_mensual = datos_producto['Utilidad'].mean()
    
    # Volatilidad de utilidad
    volatilidad = datos_producto['Utilidad'].std()
    
    return {
        'producto': prod,
        'resumen_financiero': {
            'ingreso_total': int(ingreso_total),
            'costo_total': int(costo_total),
            'utilidad_total': int(utilidad_total),
            'margen_bruto_pct': round(margen_bruto, 2),
            'roi_pct': round(roi, 2)
        },
        'metricas_operativas': {
            'unidades_producidas': int(unidades_producidas),
            'unidades_vendidas': int(unidades_vendidas),
            'tasa_venta_pct': round(tasa_venta, 2),
            'rotacion_inventario': round(rotacion_inventario, 2),
            'precio_promedio_venta': int(precio_promedio),
            'costo_unitario_promedio': int(costo_unitario_promedio),
            'utilidad_por_unidad': int(utilidad_por_unidad)
        },
        'promedios_mensuales': {
            'ingreso_mensual': int(ingreso_mensual),
            'costo_mensual': int(costo_mensual),
            'utilidad_mensual': int(utilidad_mensual),
            'unidades_vendidas_mensual': int(unidades_vendidas_mensual)
        },
        'variabilidad': {
            'utilidad_max_mensual': int(utilidad_max_mensual),
            'utilidad_min_mensual': int(utilidad_min_mensual),
            'utilidad_prom_mensual': int(utilidad_prom_mensual),
            'volatilidad_utilidad': int(volatilidad)
        }
    }


def calcular_metricas_empresa(datos):
    """Calcula métricas agregadas de la empresa."""
    productos = datos['Producto'].unique()
    
    ingreso_total = datos['Ingreso_Total'].sum()
    costo_total = datos['Costo_Total'].sum()
    utilidad_total = datos['Utilidad'].sum()
    
    meses_unicos = datos[['Año', 'Mes']].drop_duplicates().shape[0]
    
    metricas_por_producto = {}
    for prod in productos:
        mask = datos['Producto'] == prod
        metricas_por_producto[prod] = calcular_metricas_producto(datos[mask])
    
    # Contribución por producto
    contribuciones = {}
    for prod in productos:
        util_prod = datos[datos['Producto'] == prod]['Utilidad'].sum()
        contribuciones[prod] = round(util_prod / utilidad_total * 100, 2) if utilidad_total > 0 else 0
    
    return {
        'empresa': 'InnovaCorp',
        'periodo': f"{datos['Año'].min()} - {datos['Año'].max()}",
        'total_meses': meses_unicos,
        'resumen_general': {
            'ingreso_total': int(ingreso_total),
            'costo_total': int(costo_total),
            'utilidad_total': int(utilidad_total),
            'margen_empresa_pct': round((utilidad_total / ingreso_total * 100) if ingreso_total > 0 else 0, 2)
        },
        'ingresos_por_producto': {prod: int(datos[datos['Producto'] == prod]['Ingreso_Total'].sum()) for prod in productos},
        'utilidad_por_producto': {prod: int(datos[datos['Producto'] == prod]['Utilidad'].sum()) for prod in productos},
        'contribucion_por_producto': contribuciones,
        'metricas_por_producto': metricas_por_producto
    }


def formatear_numero(numero):
    """Formatea un número con separadores de miles."""
    if isinstance(numero, float):
        return f'{numero:,.2f}'
    return f'{numero:,}'


def imprimir_resumen(metricas):
    """Imprime un resumen formateado de las métricas."""
    print('=' * 70)
    print(f'  REPORTE DE MÉTRICAS - {metricas["empresa"]}')
    print(f'  Período: {metricas["periodo"]} ({metricas["total_meses"]} meses)')
    print('=' * 70)
    
    print('\n📊 RESUMEN GENERAL DE LA EMPRESA')
    print('-' * 50)
    resumen = metricas['resumen_general']
    print(f'  Ingreso Total:     ${formatear_numero(resumen["ingreso_total"])}')
    print(f'  Costo Total:       ${formatear_numero(resumen["costo_total"])}')
    print(f'  Utilidad Total:    ${formatear_numero(resumen["utilidad_total"])}')
    print(f'  Margen Empresa:    {resumen["margen_empresa_pct"]}%')
    
    print('\n📈 CONTRIBUCIÓN POR PRODUCTO')
    print('-' * 50)
    for prod, contrib in metricas['contribucion_por_producto'].items():
        util = metricas['utilidad_por_producto'][prod]
        print(f'  {prod}: {contrib}% (${formatear_numero(util)})')
    
    print('\n📋 MÉTRICAS DETALLADAS POR PRODUCTO')
    print('-' * 50)
    
    for prod, m in metricas['metricas_por_producto'].items():
        print(f'\n🔹 {prod}')
        print(f'  Financiero:')
        print(f'    Ingreso: ${formatear_numero(m["resumen_financiero"]["ingreso_total"])}')
        print(f'    Costo:   ${formatear_numero(m["resumen_financiero"]["costo_total"])}')
        print(f'    Utilidad:${formatear_numero(m["resumen_financiero"]["utilidad_total"])}')
        print(f'    Margen:  {m["resumen_financiero"]["margen_bruto_pct"]}%')
        print(f'    ROI:     {m["resumen_financiero"]["roi_pct"]}%')
        
        print(f'  Operativo:')
        print(f'    Producidas:  {formatear_numero(m["metricas_operativas"]["unidades_producidas"])} uds')
        print(f'    Vendidas:    {formatear_numero(m["metricas_operativas"]["unidades_vendidas"])} uds')
        print(f'    Tasa venta:  {m["metricas_operativas"]["tasa_venta_pct"]}%')
        print(f'    Precio prom: ${formatear_numero(m["metricas_operativas"]["precio_promedio_venta"])}')
        
        print(f'  Mensual (promedio):')
        print(f'    Ingreso:  ${formatear_numero(m["promedios_mensuales"]["ingreso_mensual"])}')
        print(f'    Utilidad: ${formatear_numero(m["promedios_mensuales"]["utilidad_mensual"])}')
    
    print('\n' + '=' * 70)
