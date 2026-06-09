import datetime
import random


def generar_compra_inicial(
    productos,
    proveedores,
    depositos,
    metodos_pago_proveedores,
    estados_pago_proveedores
):
    contador_FT = {
        "ft_hogar" : 1,
        "ft_tech" : 1
    }
    
    contador_pedidos = {
        "ID-T" : 1,
        "ID-H" : 1
    }
    
    tipo_pedido = "normal"
    
    fecha_base_compra = datetime.datetime(2024, 12, 31, 8, 0, 0)
    minutos_acumulados = {
        "Tech Distribuciones SA" : 0,
        "Hogar Interior SRL" : 0
    }
    
    # Listas
    stock_actual = {}
    pedidos_data = []
    detalle_pedidos_data = []
    pedidos_en_camino = {}
    
    # Recorremos los depósitos en cada provincia y el stock de las ciudades
    for deposito, provincias_deposito in depositos.items():
        
        for proveedor, datos_proveedor in proveedores.items():
            
            minutos_acumulados[proveedor] += random.randint(10,45)
            fecha_compra = fecha_base_compra + datetime.timedelta(
                minutes=minutos_acumulados[proveedor]
            )
            
            metodo_pago = random.choices(
                list(metodos_pago_proveedores.keys()),
                weights=[
                    datos_metodo["probabilidad"]
                    for datos_metodo in metodos_pago_proveedores.values()
                ],
                k=1
            )[0]
            
            estado_pago = random.choices(
                list(estados_pago_proveedores.keys()),
                weights=list(
                    estados_pago_proveedores.values()
                ),
                k=1
            )[0]
            
            # Generamos el ID del pedido
            if proveedor == "Tech Distribuciones SA":
                
                numero_pedido = contador_pedidos["ID-T"]
                id_pedido = f"ID-T-{numero_pedido:06}"
                contador_pedidos["ID-T"] += 1
                ft = f"FT-A-0001-{contador_FT['ft_tech']:08}"
                contador_FT["ft_tech"] += 1
            
            elif proveedor == "Hogar Interior SRL":
                
                numero_pedido = contador_pedidos["ID-H"]
                id_pedido = f"ID-H-{numero_pedido:06}"
                contador_pedidos["ID-H"] += 1
                ft = f"FT-A-0001-{contador_FT['ft_hogar']:08}"
                contador_FT["ft_hogar"] += 1
            
            # Variables del pedido
            subtotal_pedido = 0
            
            # Recorremos los productos
            for producto, datos_producto in productos.items():
                
                # Verificamos si el producto pertenece al proveedor
                if datos_producto["proveedor"] != proveedor:
                    continue
                
                # Stock inicial
                cantidad_stock = random.randint(100,150)
                
                # Costos
                costo_unitario = datos_producto["costo_base"]
                
                subtotal_producto = round(
                    cantidad_stock * costo_unitario,2
                )
                
                iva_producto = round (
                    subtotal_producto * 0.21,2
                )
                
                total_producto = round (
                    subtotal_producto + iva_producto, 2
                )
                
                subtotal_pedido += subtotal_producto
                
                clave = (
                    deposito,
                    proveedor,
                    producto
                )

                stock_actual[clave] = cantidad_stock
                
                # Detallamos el pedido
                detalle_pedidos_data.append([
                    id_pedido,
                    fecha_compra,
                    producto,
                    cantidad_stock,
                    costo_unitario,
                    subtotal_producto,
                    iva_producto,
                    total_producto
                ])
                
            # Impuestos del pedido
            subtotal_pedido = round(
                subtotal_pedido,2
            )
            
            iva_pedido = round(
                subtotal_pedido * datos_proveedor ["iva_compra"],2
            )
            
            perc_iva = round(
                subtotal_pedido * datos_proveedor["perc_iva"],2
            )
            
            iibb = round(
                subtotal_pedido * datos_proveedor["iibb"],2
            )
            
            costo_envio = round(
                datos_proveedor["costo_envio"],2
            )
            
            total_pedido = round(
                subtotal_pedido
                + iva_pedido
                + perc_iva
                + iibb
                + costo_envio,
                2
            )
            
            # Cabecera del pedido
            pedidos_data.append([
                id_pedido,
                proveedor,
                fecha_compra,
                fecha_compra+datetime.timedelta(days=3),
                deposito,
                ft,
                tipo_pedido,
                subtotal_pedido,
                iva_pedido,
                perc_iva,
                iibb,
                costo_envio,
                total_pedido,
                metodo_pago,
                estado_pago           
            ])
            
    return (
        stock_actual,
        pedidos_en_camino,
        pedidos_data,
        detalle_pedidos_data,
        contador_pedidos,
        contador_FT
    )
    
    

def generar_pedido_reposicion(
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
    estados_pago_proveedores
):

    proveedor = datos_producto["proveedor"]
    stock_maximo = datos_producto["stock_max"]
    dia_semana = fecha_venta.weekday()

    generar_pedido = False
    tipo_pedido = None

    # Pedido urgente
    if stock_actual[clave] <= stock_maximo * 0.1:

        generar_pedido = True
        tipo_pedido = "urgente"
        dias_entrega = 1

    # Pedido normal
    elif dia_semana in (1, 3) and stock_actual[clave] <= stock_maximo * 0.4:

        generar_pedido = True
        tipo_pedido = "normal"
        dias_entrega = 3

    # Si no cumple ninguna condición, no se genera pedido
    if not generar_pedido:
        return

    # Evita duplicar pedidos en tránsito
    if clave in pedidos_en_camino:
        return
    
    fecha_pedido = fecha_venta + datetime.timedelta(
        minutes=random.randint(5, 180)
    )
    
    fecha_llegada = fecha_pedido + datetime.timedelta(days=dias_entrega)

    # Clave para cada pedido
    clave_pedido = (
        proveedor,
        deposito,
        fecha_venta.date(),
        tipo_pedido
    )

    # Cantidad que vamos a pedir
    cantidad_pedido = stock_maximo - stock_actual[clave]

    costo_unitario = datos_producto["costo_base"]

    subtotal = round(cantidad_pedido * costo_unitario, 2)
    iva = round(subtotal * 0.21, 2)
    total = round(subtotal + iva, 2)

    # Si el pedido no existe, creamos uno
    if clave_pedido not in pedidos_generados:

        if proveedor == "Tech Distribuciones SA":

            numero = contador_pedidos["ID-T"]
            id_pedido = f"ID-T-{numero:06}"
            ft = f"FT-A-0001-{contador_FT['ft_tech']:08}"

            contador_pedidos["ID-T"] += 1
            contador_FT["ft_tech"] += 1

        else:

            numero = contador_pedidos["ID-H"]
            id_pedido = f"ID-H-{numero:06}"
            ft = f"FT-A-0001-{contador_FT['ft_hogar']:08}"

            contador_pedidos["ID-H"] += 1
            contador_FT["ft_hogar"] += 1

        metodo_pago = random.choices(
            list(metodos_pago_proveedores.keys()),
            weights=[
                datos_metodo["probabilidad"]
                for datos_metodo in metodos_pago_proveedores.values()
            ],
            k=1
        )[0]
            
        estado_pago = random.choices(
            list(estados_pago_proveedores.keys()),
            weights=list(
                estados_pago_proveedores.values()
            ),
            k=1
        )[0]
        
        # Estructura base del pedido
        pedidos_generados[clave_pedido] = {
            "id_pedido": id_pedido,
            "proveedor": proveedor,
            "fecha_pedido": fecha_pedido,
            "fecha_llegada": fecha_llegada,
            "deposito": deposito,
            "ft": ft,
            "tipo_pedido": tipo_pedido,
            "metodo_pago" : metodo_pago,
            "estado_pago" : estado_pago,
            "productos": []
        }
    
    # Agregamos los productos al pedido existente
    pedidos_generados[clave_pedido]["productos"].append({
        "producto": clave[2],
        "cantidad": cantidad_pedido,
        "costo_unitario": costo_unitario,
        "subtotal": subtotal,
        "iva": iva,
        "total": total
    })

    # Marcamos pedido como "en camino"
    pedidos_en_camino[clave] = {
        "cantidad": cantidad_pedido,
        "fecha_llegada": fecha_llegada
    }