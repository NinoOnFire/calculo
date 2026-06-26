import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import numpy as np
import pandas as pd
import os


def formato_peso(valor):
    """Formatea un número como peso chileno."""
    if abs(valor) >= 1_000_000:
        return f'${valor/1_000_000:,.1f}M'
    elif abs(valor) >= 1_000:
        return f'${valor/1_000:,.0f}K'
    return f'${valor:,.0f}'


def grafico_modelos(producto, modelos, datos, carpeta_salida):
    """Gráfica los modelos de ingreso, costo y utilidad."""
    fig, axes = plt.subplots(2, 2, figsize=(14, 10))
    fig.suptitle(f'Análisis de Derivadas - {producto}', fontsize=16, fontweight='bold')
    
    x_datos = datos['Unidades_Vendidas'].values.astype(float)
    x_range = np.linspace(x_datos.min() * 0.8, x_datos.max() * 1.2, 200)
    
    # Gráfico 1: Ingreso
    ax1 = axes[0, 0]
    ax1.scatter(x_datos, datos['Ingreso_Total'].values, alpha=0.5, s=20, color='#2196F3', label='Datos reales')
    ax1.plot(x_range, modelos['ingreso'](x_range), 'b-', linewidth=2, label='Modelo I(x)')
    ax1.set_title('Función de Ingreso I(x)', fontsize=12)
    ax1.set_xlabel('Unidades vendidas')
    ax1.set_ylabel('Ingreso ($)')
    ax1.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, p: formato_peso(x)))
    ax1.legend()
    ax1.grid(True, alpha=0.3)
    
    # Gráfico 2: Costo
    ax2 = axes[0, 1]
    ax2.scatter(x_datos, datos['Costo_Total'].values, alpha=0.5, s=20, color='#F44336', label='Datos reales')
    ax2.plot(x_range, modelos['costo'](x_range), 'r-', linewidth=2, label='Modelo C(x)')
    ax2.set_title('Función de Costo C(x)', fontsize=12)
    ax2.set_xlabel('Unidades vendidas')
    ax2.set_ylabel('Costo ($)')
    ax2.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, p: formato_peso(x)))
    ax2.legend()
    ax2.grid(True, alpha=0.3)
    
    # Gráfico 3: Utilidad
    ax3 = axes[1, 0]
    ax3.scatter(x_datos, datos['Utilidad'].values, alpha=0.5, s=20, color='#4CAF50', label='Datos reales')
    ax3.plot(x_range, modelos['utilidad'](x_range), 'g-', linewidth=2, label='Modelo U(x)')
    ax3.axhline(y=0, color='gray', linestyle='--', alpha=0.5)
    ax3.set_title('Función de Utilidad U(x) = I(x) - C(x)', fontsize=12)
    ax3.set_xlabel('Unidades vendidas')
    ax3.set_ylabel('Utilidad ($)')
    ax3.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, p: formato_peso(x)))
    ax3.legend()
    ax3.grid(True, alpha=0.3)
    
    # Gráfico 4: Derivada de utilidad
    ax4 = axes[1, 1]
    x_range_d = np.linspace(x_datos.min() * 0.8, x_datos.max() * 1.2, 200)
    
    # Calcular derivada numéricamente
    dx = 0.001
    derivada_vals = (modelos['utilidad'](x_range_d + dx) - modelos['utilidad'](x_range_d - dx)) / (2 * dx)
    
    ax4.plot(x_range_d, derivada_vals, 'purple', linewidth=2, label="U'(x)")
    ax4.axhline(y=0, color='gray', linestyle='--', alpha=0.5)
    ax4.fill_between(x_range_d, derivada_vals, 0, where=(derivada_vals > 0), alpha=0.3, color='green', label="U'(x) > 0 (creciente)")
    ax4.fill_between(x_range_d, derivada_vals, 0, where=(derivada_vals < 0), alpha=0.3, color='red', label="U'(x) < 0 (decreciente)")
    ax4.set_title("Derivada de Utilidad U'(x)", fontsize=12)
    ax4.set_xlabel('Unidades vendidas')
    ax4.set_ylabel("dU/dx")
    ax4.legend()
    ax4.grid(True, alpha=0.3)
    
    plt.tight_layout()
    ruta = os.path.join(carpeta_salida, f'{producto}_modelos.png')
    plt.savefig(ruta, dpi=150, bbox_inches='tight')
    plt.close()
    return ruta


def grafico_maximo(producto, maximo, datos, carpeta_salida):
    """Gráfica el punto máximo de utilidad."""
    fig, ax = plt.subplots(figsize=(12, 7))
    
    x_datos = datos['Unidades_Vendidas'].values.astype(float)
    x_range = np.linspace(x_datos.min() * 0.8, x_datos.max() * 1.2, 200)
    
    # Plotear utilidad
    ax.scatter(x_datos, datos['Utilidad'].values, alpha=0.4, s=30, color='#4CAF50')
    
    # Modelo de utilidad
    from modelo import ajustar_modelo
    util_poly, _ = ajustar_modelo(x_datos, datos['Utilidad'].values, grado=3)
    ax.plot(x_range, util_poly(x_range), 'g-', linewidth=2, label='U(x)')
    
    # Punto máximo
    ax.scatter([maximo['unidades']], [maximo['utilidad']], 
              color='red', s=200, zorder=5, marker='*', label=f'Máximo: {maximo["unidades"]:.0f} unidades')
    
    # Líneas de referencia
    ax.axvline(x=maximo['unidades'], color='red', linestyle='--', alpha=0.5)
    ax.axhline(y=maximo['utilidad'], color='red', linestyle='--', alpha=0.5)
    ax.axhline(y=0, color='gray', linestyle='-', alpha=0.3)
    
    # Anotación
    ax.annotate(f'Utilidad máxima: {formato_peso(maximo["utilidad"])}\n'
                f'Unidades óptimas: {maximo["unidades"]:.0f}',
                xy=(maximo['unidades'], maximo['utilidad']),
                xytext=(maximo['unidades'] * 1.1, maximo['utilidad'] * 0.9),
                fontsize=11,
                bbox=dict(boxstyle='round,pad=0.5', facecolor='yellow', alpha=0.8),
                arrowprops=dict(arrowstyle='->', color='black'))
    
    ax.set_title(f'Punto de Utilidad Máxima - {producto}', fontsize=14, fontweight='bold')
    ax.set_xlabel('Unidades vendidas', fontsize=12)
    ax.set_ylabel('Utilidad ($)', fontsize=12)
    ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, p: formato_peso(x)))
    ax.legend(fontsize=11)
    ax.grid(True, alpha=0.3)
    
    plt.tight_layout()
    ruta = os.path.join(carpeta_salida, f'{producto}_maximo.png')
    plt.savefig(ruta, dpi=150, bbox_inches='tight')
    plt.close()
    return ruta


def grafico_evolucion_mensual(datos, carpeta_salida):
    """Gráfica la evolución mensual de ingresos, costos y utilidad."""
    fig, axes = plt.subplots(3, 1, figsize=(14, 12), sharex=True)
    
    productos = datos['Producto'].unique()
    colores = {'Producto A': '#2196F3', 'Producto B': '#FF9800', 'Producto C': '#4CAF50'}
    
    # Agrupar por mes
    evol = datos.groupby(['Año', 'Mes']).agg({
        'Ingreso_Total': 'sum',
        'Costo_Total': 'sum',
        'Utilidad': 'sum'
    }).reset_index()
    evol['Periodo'] = range(len(evol))
    
    for prod in productos:
        mask = datos['Producto'] == prod
        evol_prod = datos[mask].groupby(['Año', 'Mes']).agg({
            'Ingreso_Total': 'sum',
            'Costo_Total': 'sum',
            'Utilidad': 'sum'
        }).reset_index()
        evol_prod['Periodo'] = range(len(evol_prod))
        
        axes[0].plot(evol_prod['Periodo'], evol_prod['Ingreso_Total'], 
                    label=prod, color=colores[prod], linewidth=2)
        axes[1].plot(evol_prod['Periodo'], evol_prod['Costo_Total'], 
                    label=prod, color=colores[prod], linewidth=2)
        axes[2].plot(evol_prod['Periodo'], evol_prod['Utilidad'], 
                    label=prod, color=colores[prod], linewidth=2)
    
    axes[0].set_title('Evolución de Ingresos', fontsize=13, fontweight='bold')
    axes[0].set_ylabel('Ingreso ($)')
    axes[0].yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, p: formato_peso(x)))
    axes[0].legend()
    axes[0].grid(True, alpha=0.3)
    
    axes[1].set_title('Evolución de Costos Totales', fontsize=13, fontweight='bold')
    axes[1].set_ylabel('Costo ($)')
    axes[1].yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, p: formato_peso(x)))
    axes[1].legend()
    axes[1].grid(True, alpha=0.3)
    
    axes[2].set_title('Evolución de Utilidad', fontsize=13, fontweight='bold')
    axes[2].set_ylabel('Utilidad ($)')
    axes[2].set_xlabel('Período (meses)')
    axes[2].yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, p: formato_peso(x)))
    axes[2].axhline(y=0, color='gray', linestyle='--', alpha=0.5)
    axes[2].legend()
    axes[2].grid(True, alpha=0.3)
    
    plt.tight_layout()
    ruta = os.path.join(carpeta_salida, 'evolucion_mensual.png')
    plt.savefig(ruta, dpi=150, bbox_inches='tight')
    plt.close()
    return ruta


def grafico_estacionalidad(datos, carpeta_salida):
    """Gráfica el patrón estacional promedio."""
    fig, ax = plt.subplots(figsize=(12, 6))
    
    productos = datos['Producto'].unique()
    colores = {'Producto A': '#2196F3', 'Producto B': '#FF9800', 'Producto C': '#4CAF50'}
    
    for prod in productos:
        mask = datos['Producto'] == prod
        estacional = datos[mask].groupby('Mes')['Utilidad'].mean()
        ax.plot(estacional.index, estacional.values, 
               marker='o', label=prod, color=colores[prod], linewidth=2)
    
    ax.set_title('Patrón Estacional de Utilidad (Promedio)', fontsize=14, fontweight='bold')
    ax.set_xlabel('Mes', fontsize=12)
    ax.set_ylabel('Utilidad promedio ($)', fontsize=12)
    ax.set_xticks(range(1, 13))
    ax.set_xticklabels(['Ene', 'Feb', 'Mar', 'Abr', 'May', 'Jun', 
                        'Jul', 'Ago', 'Sep', 'Oct', 'Nov', 'Dic'])
    ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, p: formato_peso(x)))
    ax.legend()
    ax.grid(True, alpha=0.3)
    
    plt.tight_layout()
    ruta = os.path.join(carpeta_salida, 'estacionalidad.png')
    plt.savefig(ruta, dpi=150, bbox_inches='tight')
    plt.close()
    return ruta


def grafico_comparativo_maximos(resultados, carpeta_salida):
    """Compara los máximos de utilidad entre productos."""
    fig, ax = plt.subplots(figsize=(10, 6))
    
    productos = []
    unidades = []
    utilidades = []
    colores = ['#2196F3', '#FF9800', '#4CAF50']
    
    for r in resultados:
        productos.append(r['producto'])
        unidades.append(r['maximo']['unidades'])
        utilidades.append(r['maximo']['utilidad'])
    
    bars = ax.bar(productos, utilidades, color=colores, alpha=0.8, edgecolor='black')
    
    for bar, uni in zip(bars, unidades):
        ax.text(bar.get_x() + bar.get_width()/2., bar.get_height() + max(utilidades)*0.02,
                f'{uni:.0f} uds',
                ha='center', va='bottom', fontweight='bold', fontsize=11)
    
    ax.set_title('Comparación de Utilidad Máxima por Producto', fontsize=14, fontweight='bold')
    ax.set_ylabel('Utilidad Máxima ($)', fontsize=12)
    ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, p: formato_peso(x)))
    ax.grid(axis='y', alpha=0.3)
    
    plt.tight_layout()
    ruta = os.path.join(carpeta_salida, 'comparativa_maximos.png')
    plt.savefig(ruta, dpi=150, bbox_inches='tight')
    plt.close()
    return ruta


def grafico_margen_utilidad(datos, carpeta_salida):
    """Gráfica el margen de utilidad por producto y mes."""
    fig, ax = plt.subplots(figsize=(14, 6))
    
    productos = datos['Producto'].unique()
    colores = {'Producto A': '#2196F3', 'Producto B': '#FF9800', 'Producto C': '#4CAF50'}
    
    for prod in productos:
        mask = datos['Producto'] == prod
        margenes = datos[mask]['Margen_Utilidad_Pct'].values
        ax.plot(range(len(margenes)), margenes, 
               label=prod, color=colores[prod], linewidth=1.5, alpha=0.7)
    
    ax.axhline(y=0, color='red', linestyle='--', alpha=0.5, label='Punto de equilibrio')
    ax.set_title('Evolución del Margen de Utilidad por Producto', fontsize=14, fontweight='bold')
    ax.set_xlabel('Período (meses)', fontsize=12)
    ax.set_ylabel('Margen de Utilidad (%)', fontsize=12)
    ax.legend()
    ax.grid(True, alpha=0.3)
    
    plt.tight_layout()
    ruta = os.path.join(carpeta_salida, 'margen_utilidad.png')
    plt.savefig(ruta, dpi=150, bbox_inches='tight')
    plt.close()
    return ruta


def generar_todos_graficos(resultados, datos, carpeta_salida):
    """Genera todos los gráficos del análisis."""
    rutas = []
    
    for r in resultados:
        prod = r['producto']
        print(f'  Generando gráficos para {prod}...')
        
        ruta = grafico_modelos(prod, r['modelos'], r['datos_originales'], carpeta_salida)
        rutas.append(ruta)
        
        ruta = grafico_maximo(prod, r['maximo'], r['datos_originales'], carpeta_salida)
        rutas.append(ruta)
    
    print('  Generando gráficos generales...')
    rutas.append(grafico_evolucion_mensual(datos, carpeta_salida))
    rutas.append(grafico_estacionalidad(datos, carpeta_salida))
    rutas.append(grafico_comparativo_maximos(resultados, carpeta_salida))
    rutas.append(grafico_margen_utilidad(datos, carpeta_salida))
    
    return rutas
