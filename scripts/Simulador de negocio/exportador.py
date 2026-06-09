import pandas as pd
import os


def construir_dataframes(
    ventas_data,
    pedidos_data,
    detalle_pedidos_data,
    inventario_historico
):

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
        "Total",
        "Método de Pago",
        "Comisión %",
        "Costo Comisión",
        "Total Neto"
    ])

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
        "Total Pedidos",
        "Método de Pago",
        "Estado de Pago"
    ])

    df_detalle = pd.DataFrame(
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
    ])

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
    ])

    return df_ventas, df_pedidos, df_detalle, df_inventario


def ordenar_dataframes(
    df_ventas, df_pedidos, 
    df_detalle, 
    df_inventario):

    df_ventas = df_ventas.sort_values(by="Fecha")
    df_pedidos = df_pedidos.sort_values(by="Fecha Pedido")
    df_detalle = df_detalle.sort_values(by="Fecha Pedido")
    df_inventario = df_inventario.sort_values(by=["Fecha", "Depósito"])

    return df_ventas, df_pedidos, df_detalle, df_inventario

def aplicar_formatos(
    worksheet,
    dataframe,
    formato_moneda,
    formato_porcentaje
):
    columnas_moneda = [
        "Precio Unitario",
        "Subtotal",
        "IVA",
        "Total",
        "Costo Comisión",
        "Total Neto",
        "Percepción IVA",
        "IIBB",
        "Costo Envío",
        "Total Pedidos",
        "Costo Unitario",
        "Total Productos"
    ]
    
    columnas_porcentaje = [
        "Comisión %"
    ]
    
    for indice, columna in enumerate(dataframe.columns):
        if columna in columnas_moneda:
            worksheet.set_column(indice, indice, 15, formato_moneda)
            
        elif columna in columnas_porcentaje:
            worksheet.set_column(indice, indice, 12, formato_porcentaje)
            
        else:
            worksheet.set_column(indice, indice, 18)

def exportar_excel(
    df_ventas, 
    df_pedidos, 
    df_detalle_pedidos, 
    df_inventario, 
    output_excel):

    # Asegura que exista la carpeta de salida
    os.makedirs(os.path.dirname(output_excel), exist_ok=True)

    with pd.ExcelWriter(output_excel, engine="xlsxwriter") as writer:

        df_ventas.to_excel(writer, sheet_name="Ventas", index=False)
        df_pedidos.to_excel(writer, sheet_name="Pedidos", index=False)
        df_detalle_pedidos.to_excel(writer, sheet_name="Detalle de Pedidos", index=False)
        df_inventario.to_excel(writer, sheet_name="Inventario Histórico", index=False)
        
        workbook = writer.book
        
        formato_moneda = workbook.add_format({
            "num_format" : '$ #,##0.00'
        })
        
        formato_porcentaje = workbook.add_format({
            "num_format" : '0.0%'
        })
        
        aplicar_formatos(
            writer.sheets["Ventas"], 
            df_ventas, 
            formato_moneda, 
            formato_porcentaje
        )
        
        aplicar_formatos(
            writer.sheets["Pedidos"], 
            df_pedidos, 
            formato_moneda, 
            formato_porcentaje
        )
        aplicar_formatos(
            writer.sheets["Detalle de Pedidos"], 
            df_detalle_pedidos, 
            formato_moneda, 
            formato_porcentaje
        )
        
def exportar_csv(
    df_ventas,
    df_pedidos,
    df_detalle_pedidos,
    df_inventario,
    output_dir
):
    os.makedirs(output_dir, exist_ok=True)
    
    df_ventas.to_csv(
        os.path.join(output_dir, "ventas.csv"),
        index=False,
        encoding="utf-8-sig"
    )
    
    df_pedidos.to_csv(
        os.path.join(output_dir, "pedidos.csv"),
        index=False,
        encoding="utf-8-sig"
    )
    
    df_detalle_pedidos.to_csv(
        os.path.join(output_dir, "detalle_pedidos.csv"),
        index=False,
        encoding="utf-8-sig"
    )
    
    df_inventario.to_csv(
        os.path.join(output_dir, "inventario_historico.csv"),
        index=False,
        encoding="utf-8-sig"
    )