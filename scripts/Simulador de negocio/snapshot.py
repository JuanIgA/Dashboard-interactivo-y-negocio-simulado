def registrar_snapshot_inventario (
    fecha_actual,
    stock_actual,
    productos,
    inventario_historico
):
    for clave_stock, cantidad_stock in stock_actual.items():
        
        deposito, proveedor, producto = clave_stock
        
        inventario_historico.append([
            fecha_actual,
            deposito,
            proveedor,
            producto,
            cantidad_stock,
            productos[producto]["stock_min"],
            productos[producto]["stock_max"]
        ])