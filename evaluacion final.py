# Curso: Fundamentos de Programación (213022) - UNAD
# Actividad: Fase 5 - Evaluación Final POA
# Problema 3: Control de inventario y cálculo de reabastecimiento
# ==============================================================================

def calcular_cantidad_pedir(stock_actual, stock_minimo):
    """
    Determina la cantidad exacta de unidades a pedir para un artículo.
    Recibe: stock_actual (int), stock_minimo (int)
    Retorna: cantidad_pedir (int)
    """
    if stock_actual < stock_minimo:
        cantidad_pedir = stock_minimo - stock_actual
    else:
        cantidad_pedir = 0
    return cantidad_pedir


def generar_informe_reabastecimiento(matriz_inventario):
    """
    Recorre la matriz de inventario, invoca la función de cálculo
    y muestra el reporte en pantalla.
    """
    print("=" * 60)
    print("       INFORME DE REABASTECIMIENTO DE INVENTARIO")
    print("=" * 60)
    print(f"{'ARTÍCULO':<30} | {'CANTIDAD A PEDIR':>20}")
    print("-" * 60)

    for articulo in matriz_inventario:
        codigo = articulo[0]
        nombre = articulo[1]
        stock_actual = articulo[2]
        stock_minimo = articulo[3]

        a_pedir = calcular_cantidad_pedir(stock_actual, stock_minimo)

        print(f"{nombre:<30} | {a_pedir:>15} unds.")

    print("=" * 60)


if __name__ == "__main__":
    inventario = [
        ["ART-001", "Teclado Mecánico USB", 12, 20],
        ["ART-002", "Mouse Inalámbrico", 35, 30],
        ["ART-003", "Monitor LED 24 pulgadas", 5, 15],
        ["ART-004", "Cable HDMI 2 metros", 40, 40],
        ["ART-005", "Diadema con Micrófono", 8, 12],
        ["ART-006", "Memoria USB 64GB", 25, 10]
    ]
    generar_informe_reabastecimiento(inventario)
