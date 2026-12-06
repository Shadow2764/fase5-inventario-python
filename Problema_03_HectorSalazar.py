"""Fase 5: cálculo de reabastecimiento mediante una matriz."""
# Estudiante: Héctor Alejandro Salazar Trujillo
# Grupo: 213022_730
# Programa: Ingeniería de Sistemas - Centro Neiva
# Enunciado: Anexo 4, problema 3, Fundamentos de Programación, UNAD.

INVENTARIO = [
    ["A001", "Camisa", 12, 10],
    ["A002", "Pantalón", 4, 10],
    ["A003", "Chaqueta", 8, 12],
    ["A004", "Zapatos", 0, 5],
    ["A005", "Gorra", 6, 6],
]


def calcular_cantidad_pedido(stock_actual, stock_minimo):
    """Devuelve las unidades faltantes; ambos stocks deben ser enteros >= 0."""
    if type(stock_actual) is not int or type(stock_minimo) is not int:
        raise ValueError("Las cantidades deben ser números enteros.")
    if stock_actual < 0 or stock_minimo < 0:
        raise ValueError("Las cantidades no pueden ser negativas.")

    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    return 0


def generar_pedidos(inventario):
    """Recorre la matriz y devuelve pares de nombre y cantidad a pedir."""
    pedidos = []
    for articulo in inventario:
        nombre = articulo[1]
        stock_actual = articulo[2]
        stock_minimo = articulo[3]
        cantidad = calcular_cantidad_pedido(stock_actual, stock_minimo)
        pedidos.append([nombre, cantidad])
    return pedidos


def mostrar_informe(pedidos):
    """Presenta el nombre de cada artículo y las unidades solicitadas."""
    print("INFORME DE REABASTECIMIENTO")
    print(f"{'Artículo':<20}{'Cantidad a pedir':>18}")
    for nombre, cantidad in pedidos:
        print(f"{nombre:<20}{cantidad:>18}")


def main():
    try:
        pedidos = generar_pedidos(INVENTARIO)
        mostrar_informe(pedidos)
    except ValueError as error:
        print(f"Datos inválidos: {error}")


if __name__ == "__main__":
    main()
