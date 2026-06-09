# Script original utilizado como referencia antes de modularizar el proyecto.
# No forma parte del flujo principal de ejecución.

from data import provincias, ciudades, productos, proveedores, vendedores, depositos

from generar_compras import (
    stock_actual,
    pedidos_en_camino,
    pedidos_data,
    detalle_pedidos_data,
    contador_pedidos,
    contador_FT
)

from faker import Faker
import pandas as pd
import random
import datetime
import locale
import os

# -------------------------------------------------------------------
# Configuramos rutas
# -------------------------------------------------------------------

BASE_DIR = os.path.dirname(os.path.dirname(__file__))

output_excel = os.path.join(
    BASE_DIR,
    "outputs",
    "ventas_simuladas.xlsx"
)

os.makedirs(
    os.path.join(BASE_DIR, "outputs"),
    exist_ok=True
)

locale.setlocale(locale.LC_TIME, 'es_ES.utf-8')

fake = Faker("es_AR")

# -------------------------------------------------------------------
# Variables
# -------------------------------------------------------------------

ventas_data = []
ventas_generadas = []
inventario_historico = []
pedidos_generados = {}

id_venta = 1

ft_tech = contador_FT["ft_tech"]
ft_hogar = contador_FT["ft_hogar"]



def obtener_deposito(provincia):
    for deposito, provincias_deposito in depositos.items():
        if provincia in provincias_deposito:
            return deposito
    return None

# -------------------------------------------------------------------
# Generamos las ventas
# -------------------------------------------------------------------

for x in range(10000):

    fecha_venta = datetime.datetime(
        2025,
        random.randint(1, 12),
        random.randint(1, 28),
        random.randint(0, 23),
        random.randint(0, 59),
        random.randint(0, 59)
    )

    provincia = random.choice(provincias)

    ciudad = random.choice(ciudades[provincia])

    vendedor = random.choice(vendedores[ciudad])

    cliente = fake.name()

    producto = random.choice(list(productos.keys()))

    cantidad_vendida = random.randint(40, 60)

    ventas_generadas.append({
        "fecha": fecha_venta,
        "provincia": provincia,
        "ciudad": ciudad,
        "vendedor": vendedor,
        "cliente": cliente,
        "producto": producto,
        "cantidad": cantidad_vendida
    })

# -------------------------------------------------------------------
# Ordenamos las ventas por fechas
# -------------------------------------------------------------------

ventas_generadas.sort(
    key=lambda venta: venta["fecha"]
)

# -------------------------------------------------------------------
# Procesamos las ventas
# -------------------------------------------------------------------

ultima_fecha_snapshot = None

for venta in ventas_generadas:

    fecha_venta = venta["fecha"]
    fecha_actual = fecha_venta.date()
    
    if ultima_fecha_snapshot != fecha_actual:
        
        for clave_stock, cantidad_stock in stock_actual.items():
            
            deposito_snapshot = clave_stock[0]
            proveedor_snapshot = clave_stock[1]
            producto_snapshot = clave_stock[2]
            stock_min = productos[producto_snapshot]["stock_min"]
            stock_max = productos[producto_snapshot]["stock_max"]
            
            inventario_historico.append([
                fecha_actual,
                deposito_snapshot,
                proveedor_snapshot,
                producto_snapshot,
                cantidad_stock,
                stock_min,
                stock_max
            ])
            
            ultima_fecha_snapshot = fecha_actual
    
    provincia = venta["provincia"]

    ciudad = venta["ciudad"]

    vendedor = venta["vendedor"]

    cliente = venta["cliente"]

    producto = venta["producto"]

    cantidad_vendida = venta["cantidad"]

    datos_producto = productos[producto]

    deposito = obtener_deposito(provincia)
    
    clave = (
        deposito,
        datos_producto["proveedor"],
        producto
    )

    stock_minimo = datos_producto["stock_min"]

    stock_maximo = datos_producto["stock_max"]

    dia_semana = fecha_venta.weekday()

    # ---------------------------------------------------------------
    # Actualizamos en estado de los pedidos
    # ---------------------------------------------------------------

    for clave_stock, pedido in list(pedidos_en_camino.items()):

        if fecha_venta >= pedido["fecha_llegada"]:

            stock_actual[clave_stock] += pedido["cantidad"]

            del pedidos_en_camino[clave_stock]

    # ---------------------------------------------------------------
    # Validamos el stock actual
    # ---------------------------------------------------------------

    if stock_actual[clave] < cantidad_vendida:
        continue

    # ---------------------------------------------------------------
    # Descontamos al stock las cantidades vendidas
    # ---------------------------------------------------------------

    stock_actual[clave] -= cantidad_vendida

    # ---------------------------------------------------------------
    # Generamos datos precisos de venta
    # ---------------------------------------------------------------

    precio_unitario = round(
        random.uniform(
            datos_producto["precio_min"],
            datos_producto["precio_max"]
        ),
        2
    )

    categoria = datos_producto["categoria"]

    subtotal_venta = round(
        cantidad_vendida * precio_unitario,
        2
    )

    iva_venta = round(
        subtotal_venta * 0.21,
        2
    )

    total_venta = round(
        subtotal_venta + iva_venta,
        2
    )

    costo_unitario = datos_producto["costo_base"]

    ventas_data.append([
        id_venta,
        fecha_venta,
        provincia,
        ciudad,
        vendedor,
        cliente,
        categoria,
        producto,
        cantidad_vendida,
        precio_unitario,
        subtotal_venta,
        iva_venta,
        total_venta,
    ])

    id_venta += 1

    # ---------------------------------------------------------------
    # Determinamos a qué tipo de pedido pertenece (tipo urgente o pedido normal)
    # ---------------------------------------------------------------

    generar_pedido = False
    tipo_pedido = None

    # URGENTE
    if stock_actual[clave] <= stock_maximo * 0.1:

        generar_pedido = True

        tipo_pedido = "urgente"

        fecha_llegada = (
            fecha_venta + datetime.timedelta(days=1)
        )

    # Normal
    elif (
        dia_semana == 1 or dia_semana == 3
    ) and stock_actual[clave] <= stock_maximo * 0.4:

        generar_pedido = True

        tipo_pedido = "normal"

        fecha_llegada = (
            fecha_venta + datetime.timedelta(days=3)
        )

    # ---------------------------------------------------------------
    # Si no precisa pedido, seguimos
    # ---------------------------------------------------------------

    if not generar_pedido:
        continue

    # ---------------------------------------------------------------
    # Evitamos duplicar los pedidos en camino
    # ---------------------------------------------------------------

    if clave in pedidos_en_camino:
        continue

    # ---------------------------------------------------------------
    # Generamos los datos base del pedido
    # ---------------------------------------------------------------

    proveedor = datos_producto["proveedor"]

    clave_pedido = (
        proveedor,
        deposito,
        fecha_venta.date(),
        tipo_pedido
    )

    cantidad_pedido = (
        stock_maximo - stock_actual[clave]
    )

    costo_unitario = datos_producto["costo_base"]

    subtotal_producto = round(
        cantidad_pedido * costo_unitario,2
    )

    iva_producto = round(
        subtotal_producto * 0.21,2
    )

    total_producto = round(
        subtotal_producto + iva_producto,2
    )

    # ---------------------------------------------------------------
    # Si el pedido no existe, lo creamos
    # ---------------------------------------------------------------

    if clave_pedido not in pedidos_generados:

        if proveedor == "Tech Distribuciones SA":

            numero = contador_pedidos["ID-T"]

            id_pedido = f"ID-T-{numero:06}"

            ft = f"FT-A-0001-{ft_tech:08}"

            contador_pedidos["ID-T"] += 1

            ft_tech += 1

        else:

            numero = contador_pedidos["ID-H"]

            id_pedido = f"ID-H-{numero:06}"

            ft = f"FT-A-0001-{ft_hogar:08}"

            contador_pedidos["ID-H"] += 1

            ft_hogar += 1

        pedidos_generados[clave_pedido] = {
            "id_pedido": id_pedido,
            "proveedor": proveedor,
            "fecha_pedido": fecha_venta,
            "fecha_llegada": fecha_llegada,
            "deposito": deposito,
            "ft": ft,
            "tipo_pedido": tipo_pedido,
            "productos": []
        }

    # ---------------------------------------------------------------
    # Agregamos los productos al pedido realizado
    # ---------------------------------------------------------------

    pedidos_generados[clave_pedido]["productos"].append({
        "producto": producto,
        "cantidad": cantidad_pedido,
        "costo_unitario": costo_unitario,
        "subtotal": subtotal_producto,
        "iva": iva_producto,
        "total": total_producto
    })

    # ---------------------------------------------------------------
    # Marcamos que se encuentra un pedido en camino
    # ---------------------------------------------------------------

    pedidos_en_camino[clave] = {

        "cantidad": cantidad_pedido,

        "fecha_llegada": fecha_llegada
    }

# -------------------------------------------------------------------
# Generamos la tabla de pedidos
# -------------------------------------------------------------------

for pedido in pedidos_generados.values():

    subtotal_pedido = round(
        sum(
            producto["subtotal"]
            for producto in pedido["productos"]
        ),
        2
    )

    iva_pedido = round(
        sum(
            producto["iva"]
            for producto in pedido["productos"]
        ),
        2
    )

    perc_iva = round(
        subtotal_pedido * 0.10,
        2
    )

    iibb = round(
        subtotal_pedido * 0.03,
        2
    )

    # ---------------------------------------------------------------
    # Damos los valores a los costos
    # ---------------------------------------------------------------

    costo_envio = round(
        proveedores[pedido["proveedor"]]["costo_envio"],
        2
    )

    total_pedido = round(
        subtotal_pedido
        + iva_pedido
        + perc_iva
        + iibb
        + costo_envio,
        2
    )

    # ---------------------------------------------------------------
    # Tabla de pedidos
    # ---------------------------------------------------------------

    pedidos_data.append([
        pedido["id_pedido"],
        pedido["proveedor"],
        pedido["fecha_pedido"],
        pedido["fecha_llegada"],
        pedido["deposito"],
        pedido["ft"],
        pedido["tipo_pedido"],
        subtotal_pedido,
        iva_pedido,
        perc_iva,
        iibb,
        costo_envio,
        total_pedido
    ])

    # ---------------------------------------------------------------
    # Tabla Detalle Pedidos
    # ---------------------------------------------------------------

    for producto in pedido["productos"]:

        detalle_pedidos_data.append([
            pedido["id_pedido"],
            pedido["fecha_pedido"],
            producto["producto"],
            producto["cantidad"],
            producto["costo_unitario"],
            producto["subtotal"],
            producto["iva"],
            producto["total"]
        ])

# -------------------------------------------------------------------
# Generamos los DF
# -------------------------------------------------------------------

df_ventas = pd.DataFrame(
    ventas_data,
    columns=[
        "ID Venta",
        "Fecha",
        "Provincia",
        "Ciudad",
        "Vendedor",
        "Cliente",
        "Categoría",
        "Producto",
        "Cantidad",
        "Precio Unitario",
        "Subtotal",
        "IVA",
        "Total"
    ]
)

df_pedidos = pd.DataFrame(
    pedidos_data,
    columns=[
        "ID Pedido",
        "Proveedor",
        "Fecha Pedido",
        "Fecha Llegada",
        "Depósito",
        "FT",
        "Tipo Pedido",
        "Subtotal",
        "IVA",
        "Percepción IVA",
        "IIBB",
        "Costo Envío",
        "Total Pedidos"
    ]
)

df_detalle_pedidos = pd.DataFrame(
    detalle_pedidos_data,
    columns=[
        "ID Pedido",
        "Fecha Pedido",
        "Producto",
        "Cantidad",
        "Costo Unitario",
        "Subtotal",
        "IVA",
        "Total Productos"
    ]
)

df_inventario = pd.DataFrame(
    inventario_historico,
    columns=[
        "Fecha",
        "Depósito",
        "Proveedor",
        "Producto",
        "Stock",
        "Stock Mínimo",
        "Stock Máximo"
    ]
)

# -------------------------------------------------------------------
# Ordenamos cronológicamente
# -------------------------------------------------------------------

df_ventas = df_ventas.sort_values(by="Fecha")

df_pedidos = df_pedidos.sort_values(by="Fecha Pedido")

df_detalle_pedidos = df_detalle_pedidos.sort_values(by="Fecha Pedido")

df_inventario = df_inventario.sort_values(by=["Fecha","Depósito"])

# -------------------------------------------------------------------
# Exportamos a Excel
# -------------------------------------------------------------------

with pd.ExcelWriter(
    output_excel,
    engine="xlsxwriter"
) as writer:

    df_ventas.to_excel(
        writer,
        sheet_name="Ventas",
        index=False
    )

    df_pedidos.to_excel(
        writer,
        sheet_name="Pedidos",
        index=False
    )

    df_detalle_pedidos.to_excel(
        writer,
        sheet_name="Detalle de Pedidos",
        index=False
    )
    
    df_inventario.to_excel(
        writer,
        sheet_name="Inventario Histórico",
        index=False
    )

print("Archivo generado")