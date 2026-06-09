from data import (
    provincias,
    ciudades,
    vendedores,
    productos,
    proveedores,
    depositos,
    metodos_pago_ventas,
    metodos_pago_proveedores,
    estado_pago_proveedores
)

from generar_compras import generar_compra_inicial, generar_pedido_reposicion 

from ventas import generar_ventas
from snapshot import registrar_snapshot_inventario
from inventario import actualizar_pedidos_en_camino, obtener_deposito
from exportador import construir_dataframes, ordenar_dataframes, exportar_excel, exportar_csv

import random
import os

( stock_actual,
 pedidos_en_camino,
 pedidos_data,
 detalle_pedidos_data,
 contador_pedidos,
 contador_FT
) = generar_compra_inicial(
    productos, 
    proveedores, 
    depositos,
    metodos_pago_proveedores,
    estado_pago_proveedores
)

pedidos_generados = {}

ventas_data = []
inventario_historico = []

# ---------------------------------------------------------------
# 1. Generamos las de ventas simuladas
# ---------------------------------------------------------------
ventas_generadas = generar_ventas(
    provincias,
    ciudades,
    vendedores,
    productos,
    cantidad_ventas=10000
)

# ---------------------------------------------------------------
# 3. Procesamiento principal de ventas
# ---------------------------------------------------------------
id_venta = 1

ultima_fecha_snapshot = None

for venta in ventas_generadas:

    fecha_venta = venta["fecha"]
    fecha_actual = fecha_venta.date()

    if ultima_fecha_snapshot != fecha_actual:
        registrar_snapshot_inventario(
            fecha_actual,
            stock_actual,
            productos,
            inventario_historico
        )
        
        ultima_fecha_snapshot = fecha_actual
    
    # Actualiza stock con pedidos que llegaron
    actualizar_pedidos_en_camino(
        pedidos_en_camino,
        stock_actual,
        fecha_venta
    )

    provincia = venta["provincia"]
    ciudad = venta["ciudad"]
    vendedor = venta["vendedor"]
    cliente = venta["cliente"]
    producto = venta["producto"]
    cantidad_vendida = venta["cantidad"]

    datos_producto = productos[producto]

    # Determina depósito según ubicación
    deposito = obtener_deposito(provincia, depositos)

    clave = (
        deposito,
        datos_producto["proveedor"],
        producto
    )

    # Control de stock: si no hay suficiente, se ignora venta
    if stock_actual.get(clave, 0) < cantidad_vendida:
        continue

    # Descuento de stock por venta
    stock_actual[clave] -= cantidad_vendida

    # Generación de precio de venta
    precio_unitario = round(
        random.uniform(
            datos_producto["precio_min"],
            datos_producto["precio_max"]
        ),
        2
    )

    subtotal = round(cantidad_vendida * precio_unitario, 2)
    iva = round(subtotal * 0.21, 2)
    total = round(subtotal + iva, 2)
    metodo_pago = random.choices(
        list(metodos_pago_ventas.keys()),
        weights=[
            datos_metodo["probabilidad"]
            for datos_metodo in metodos_pago_ventas.values()
        ],
        k=1
    )[0]
    
    comision_porcentaje = metodos_pago_ventas[metodo_pago]["comision"]
    costo_comision = round(
        total * comision_porcentaje,2
    )
    
    total_neto = round(
        total - costo_comision,2
    )

    # Registro de venta
    ventas_data.append([
        id_venta,
        fecha_venta,
        provincia,
        ciudad,
        vendedor,
        cliente,
        datos_producto["categoria"],
        producto,
        cantidad_vendida,
        precio_unitario,
        subtotal,
        iva,
        total,
        metodo_pago,
        comision_porcentaje,
        costo_comision,
        total_neto
    ])

    id_venta += 1

    # Evaluación de reposición de stock
    generar_pedido_reposicion(
        clave,
        deposito,
        datos_producto,
        stock_actual,
        pedidos_en_camino,
        pedidos_generados,
        contador_pedidos,
        contador_FT,
        fecha_venta,
        metodos_pago_proveedores,
        estado_pago_proveedores
    )

# ---------------------------------------------------------------
# 4. Construcción de pedidos finales
# ---------------------------------------------------------------
for pedido in pedidos_generados.values():

    subtotal = 0
    iva = 0
    
    for producto in pedido["productos"]:
        
        subtotal += producto["subtotal"]
        iva += producto["iva"]

    subtotal = round(subtotal,2)
    iva = round(iva,2)
    
    perc_iva = round(
        subtotal * 0.10,2
    )
    
    iibb = round(
        subtotal * 0.03,2
    )

    costo_envio = round(
        proveedores[pedido["proveedor"]]["costo_envio"],2
    )

    total = round(
        subtotal 
        + iva 
        + perc_iva 
        + iibb 
        + costo_envio,
        2
    )

    pedidos_data.append([
        pedido["id_pedido"],
        pedido["proveedor"],
        pedido["fecha_pedido"],
        pedido["fecha_llegada"],
        pedido["deposito"],
        pedido["ft"],
        pedido["tipo_pedido"],
        subtotal,
        iva,
        perc_iva,
        iibb,
        costo_envio,
        total,
        pedido["metodo_pago"],
        pedido["estado_pago"],
    ])

    # Detalle de cada producto dentro del pedido
    for p in pedido["productos"]:

        detalle_pedidos_data.append([
            pedido["id_pedido"],
            pedido["fecha_pedido"],
            p["producto"],
            p["cantidad"],
            p["costo_unitario"],
            p["subtotal"],
            p["iva"],
            p["total"]
        ])

# ---------------------------------------------------------------
# 5. Construcción, ordenamiento y exportación final
# ---------------------------------------------------------------

df_ventas, df_pedidos, df_detalle, df_inventario = construir_dataframes(
    ventas_data,
    pedidos_data,
    detalle_pedidos_data,
    inventario_historico
)

df_ventas, df_pedidos, df_detalle, df_inventario = ordenar_dataframes(
    df_ventas,
    df_pedidos,
    df_detalle,
    df_inventario
)

BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

output_excel = os.path.join(
    BASE_DIR,
    "outputs",
    "ventas_simuladas.xlsx"
)

output_csv = os.path.join(
    BASE_DIR,
    "outputs",
    "csv"
)

exportar_excel(
    df_ventas,
    df_pedidos,
    df_detalle,
    df_inventario,
    output_excel
)

exportar_csv(
    df_ventas,
    df_pedidos,
    df_detalle,
    df_inventario,
    output_csv
)

print("Archivo generado correctamente")