
# Universidad Nacional Abierta y a Distancia - UNAD
# Curso: Fundamentos de Programacion
# Fase 5 - Evaluacion Final POA
# Problema 3: Gestion de inventario

# Matriz de inventario:
# [Codigo, Nombre, Stock actual, Stock minimo]

inventario = [
    ["A001", "Teclado", 5, 10],
    ["A002", "Mouse", 12, 8],
    ["A003", "Monitor", 3, 7],
    ["A004", "Audifonos", 4, 6],
    ["A005", "Memoria USB", 15, 10]
]


# Funcion para calcular la cantidad a solicitar
def calcular_reabastecimiento(stock_actual, stock_minimo):

    if stock_actual < stock_minimo:
        cantidad = stock_minimo - stock_actual
    else:
        cantidad = 0

    return cantidad


# Programa principal
print("========================================")
print("         REPORTE DE INVENTARIO")
print("========================================")

# Recorrer la matriz de inventario
for articulo in inventario:

    codigo = articulo[0]
    nombre = articulo[1]
    stock_actual = articulo[2]
    stock_minimo = articulo[3]

    # Calcular cantidad de reabastecimiento
    cantidad_pedir = calcular_reabastecimiento(
        stock_actual, stock_minimo
    )

    # Mostrar resultados
    print("\nCodigo:", codigo)
    print("Articulo:", nombre)
    print("Stock actual:", stock_actual)
    print("Stock minimo:", stock_minimo)
    print("Cantidad a solicitar:", cantidad_pedir)

    if cantidad_pedir > 0:
        print("Estado: Requiere reabastecimiento")
    else:
        print("Estado: Stock suficiente")

print("\n========================================")
print("           FIN DEL REPORTE")
print("========================================")
