import numpy as np
from scipy import optimize
from sympy import symbols, diff, solve, lambdify
import pandas as pd


def cargar_datos(ruta):
    """Carga y prepara los datos desde CSV."""
    df = pd.read_csv(ruta)
    df['Mes'] = df['Año'].astype(str) + '-' + df['Mes'].astype(str).str.zfill(2)
    df['Mes_Num'] = range(1, len(df) + 1)
    return df


def ajustar_modelo(x, y, grado=3):
    """Ajusta un polinomio de grado n a los datos."""
    coeficientes = np.polyfit(x, y, grado)
    polinomio = np.poly1d(coeficientes)
    return polinomio, coeficientes


def derivada_simbolica(polinomio, variable=None):
    """Calcula la derivada simbólica de un polinomio."""
    if variable is None:
        variable = symbols('x')
    
    # Convertir coeficientes a expresión simbólica
    grado = len(polinomio.coeffs) - 1
    expresion = sum(c * variable**(grado - i) for i, c in enumerate(polinomio.coeffs))
    
    # Calcular derivada
    derivada_expr = diff(expresion, variable)
    
    return expresion, derivada_expr, variable


def encontrar_maximo(polinomio, rango=(0, 200)):
    """Encuentra el máximo de un polinomio en un rango dado."""
    # Convertir a función numérica
    poly_func = np.poly1d(polinomio.coeffs)
    
    # Buscar el máximo usando minimización negativa
    def negativo(x):
        return -poly_func(x)
    
    resultado = optimize.minimize_scalar(negativo, bounds=rango, method='bounded')
    
    if resultado.success:
        x_max = resultado.x
        y_max = poly_func(x_max)
        return x_max, y_max
    return None, None


def puntos_criticos(derivada_poly, rango=(0, 200)):
    """Encuentra los puntos críticos (donde la derivada es cero)."""
    def funcion(x):
        return derivada_poly(x)
    
    puntos = []
    x_vals = np.linspace(rango[0], rango[1], 1000)
    
    for i in range(len(x_vals) - 1):
        if funcion(x_vals[i]) * funcion(x_vals[i+1]) < 0:
            try:
                raiz = optimize.brentq(funcion, x_vals[i], x_vals[i+1])
                puntos.append(raiz)
            except:
                pass
    
    return puntos


def clasificar_punto(segunda_derivada_func, punto):
    """Clasifica un punto crítico usando la segunda derivada."""
    valor = segunda_derivada_func(punto)
    if valor < 0:
        return "MAX"
    elif valor > 0:
        return "MIN"
    return "Punto de inflexión"


def modelo_utilidad(df_producto):
    """Crea el modelo de utilidad para un producto específico."""
    x = df_producto['Unidades_Vendidas'].values.astype(float)
    
    # Modelo de ingreso
    ingreso_poly, _ = ajustar_modelo(x, df_producto['Ingreso_Total'].values, grado=3)
    
    # Modelo de costo total
    costo_poly, _ = ajustar_modelo(x, df_producto['Costo_Total'].values, grado=3)
    
    # Modelo de utilidad
    utilidad_poly, _ = ajustar_modelo(x, df_producto['Utilidad'].values, grado=3)
    
    return {
        'ingreso': ingreso_poly,
        'costo': costo_poly,
        'utilidad': utilidad_poly
    }


def analisis_completo(df, producto):
    """Realiza el análisis completo de derivadas para un producto."""
    df_prod = df[df['Producto'] == producto].copy()
    
    # Ajustar modelos
    modelos = modelo_utilidad(df_prod)
    
    # Derivadas
    _, deriv_ingreso, x = derivada_simbolica(modelos['ingreso'])
    _, deriv_costo, _ = derivada_simbolica(modelos['costo'])
    _, deriv_utilidad, _ = derivada_simbolica(modelos['utilidad'])
    
    # Segunda derivada de utilidad
    _, segunda_deriv_util, _ = derivada_simbolica(modelos['utilidad'])
    
    # Convertir a funciones numéricas
    deriv_util_num = lambdify(x, deriv_utilidad, 'numpy')
    segunda_deriv_num = lambdify(x, segunda_deriv_util, 'numpy')
    
    # Encontrar puntos críticos
    puntos = puntos_criticos(deriv_util_num)
    
    # Clasificar puntos
    resultados = []
    for p in puntos:
        tipo = clasificar_punto(segunda_deriv_num, p)
        valor_utilidad = modelos['utilidad'](p)
        resultados.append({
            'punto': p,
            'tipo': tipo,
            'utilidad': valor_utilidad,
            'ingreso': modelos['ingreso'](p),
            'costo': modelos['costo'](p)
        })
    
    # Encontrar el máximo absoluto en el rango de datos
    x_max, util_max = encontrar_maximo(modelos['utilidad'], 
                                        rango=(df_prod['Unidades_Vendidas'].min(),
                                               df_prod['Unidades_Vendidas'].max() * 1.5))
    
    return {
        'producto': producto,
        'modelos': modelos,
        'derivadas': {
            'ingreso': deriv_util_num,
            'utilidad': deriv_util_num,
            'segunda_utilidad': segunda_deriv_num
        },
        'puntos_criticos': resultados,
        'maximo': {
            'unidades': x_max,
            'utilidad': util_max,
            'ingreso': modelos['ingreso'](x_max),
            'costo': modelos['costo'](x_max)
        },
        'datos_originales': df_prod
    }


def predecir(modelo, unidades):
    """Predice un valor usando el modelo."""
    return modelo(unidades)


def calcular_margen(ingreso, costo):
    """Calcula el margen de utilidad."""
    if ingreso == 0:
        return 0
    return ((ingreso - costo) / ingreso) * 100
