def actualizar_pedidos_en_camino(
    pedidos_en_camino,
    stock_actual,
    fecha_venta
):
    """
    Libera stock cuando los pedidos llegan a destino.
    """

    for clave_stock, pedido in list(pedidos_en_camino.items()):

        # Si la fecha de llegada ya pasó, se incorpora stock
        if fecha_venta >= pedido["fecha_llegada"]:

            stock_actual[clave_stock] += pedido["cantidad"]

            # Eliminamos el pedido del estado "en camino"
            del pedidos_en_camino[clave_stock]


def obtener_deposito(provincia, depositos):
    """
    Determina el depósito logístico según la provincia.
    """

    for deposito, provincias_deposito in depositos.items():

        if provincia in provincias_deposito:
            return deposito

    return None


# ---------------------------------------------------------------
# Helpers opcionales de stock
# (no alteran lógica, solo encapsulan operaciones)
# ---------------------------------------------------------------

def descontar_stock(stock_actual, clave, cantidad):
    stock_actual[clave] -= cantidad


def validar_stock(stock_actual, clave, cantidad):
    return stock_actual.get(clave, 0) >= cantidad