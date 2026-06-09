-- =====================================================================================================================
-- Creacion de tablas
-- =====================================================================================================================

CREATE TABLE ventas (
	id_venta INT PRIMARY KEY,
	fecha DATETIME,
	provincia VARCHAR (100),
	ciudad VARCHAR (100),
	vendedor VARCHAR (150),
	cliente VARCHAR (150),
	categoria VARCHAR (100),
	producto VARCHAR (100),
	cantidad INT,
	precio_unitario DECIMAL (12,2),
	subtotal DECIMAL (12,2),
	iva DECIMAL (12,2),
	total DECIMAL (12,2),
	metodo_pago VARCHAR (100),
	comision_pct DECIMAL (6,4),
	costo_comision DECIMAL (12,2),
	total_neto DECIMAL (12,2)
);

CREATE TABLE pedidos (
	id_pedido VARCHAR (20) PRIMARY KEY,
    proveedor VARCHAR (150),
    fecha_pedido DATETIME,
    fecha_llegada DATETIME,
    deposito VARCHAR (100),
    ft VARCHAR (30),
    tipo_pedido VARCHAR (50),
    subtotal DECIMAL (12,2),
    iva DECIMAL (12,2),
    percepcion_iva DECIMAL (12,2),	
    iibb DECIMAL (12,2),
    costo_envio DECIMAL (12,2),
    total_pedidos DECIMAL (12,2),
    metodo_pago VARCHAR (100),
    estado_pago VARCHAR (50)
);

CREATE TABLE detalle_pedidos (
	id_detalle INT AUTO_INCREMENT PRIMARY KEY,
    id_pedido VARCHAR (20),
    fecha_pedido DATETIME,
    producto VARCHAR (100),
    cantidad INT,
    costo_unitario DECIMAL (12,2),
    subtotal DECIMAL (12,2),
    iva DECIMAL (12,2),
    total_productos DECIMAL (12,2),
    FOREIGN KEY (id_pedido) REFERENCES pedidos (id_pedido)
);

CREATE TABLE inventario_historico (
	id_snapshot INT AUTO_INCREMENT PRIMARY KEY,
    fecha DATE,
    deposito VARCHAR (100),
    proveedor VARCHAR (150),
    producto VARCHAR (100),
    stock INT,
    stock_minimo INT,
    stock_maximo INT
);

-- =====================================================================================================================
-- Validación de tablas y resultado de datos
-- =====================================================================================================================

SHOW TABLES;

SELECT COUNT(*) AS total_ventas FROM ventas;
SELECT COUNT(*) AS total_pedidos FROM pedidos;
SELECT COUNT(*) AS total_detalle_pedidos FROM detalle_pedidos;
SELECT COUNT(*) AS total_snapshots FROM inventario_historico;

SELECT * FROM ventas LIMIT 10;
SELECT * FROM pedidos LIMIT 10;
SELECT * FROM detalle_pedidos LIMIT 10;
SELECT * FROM inventario_historico LIMIT 10;

SELECT COUNT(*) AS detalles_sin_pedido
FROM detalle_pedidos d
LEFT JOIN pedidos p
    ON d.id_pedido = p.id_pedido
WHERE p.id_pedido IS NULL;

SELECT COUNT(*) AS ventas FROM ventas;
SELECT COUNT(*) AS pedidos FROM pedidos;
SELECT COUNT(*) AS detalle_pedidos FROM detalle_pedidos;
SELECT COUNT(*) AS inventario FROM inventario_historico;

-- =====================================================================================================================
-- Creamos tablas virtual
-- =====================================================================================================================

CREATE OR REPLACE VIEW vw_ventas_base AS
SELECT
	id_venta,
    fecha,
    DATE(fecha) AS fecha_dia,
    YEAR(fecha) AS anio,
    MONTH(fecha) AS mes_numero,
    DAY(fecha) AS dia_mes,
    provincia,
    ciudad,
    vendedor,
    cliente,
    categoria,
    producto,
    cantidad,
    precio_unitario,
    subtotal,
    iva,
    total,
    metodo_pago,
    comision_pct,
    costo_comision,
    total_neto
FROM ventas;

-- =====================================================================================================================
-- Validamos carga de datos
-- =====================================================================================================================

SELECT *
FROM vw_ventas_base
LIMIT 10;

-- =====================================================================================================================
-- Generamos KPIS generales
-- =====================================================================================================================

CREATE OR REPLACE VIEW vw_kpi_ventas AS
SELECT
	COUNT(*) AS cantidad_ventas,
    SUM(cantidad) AS unidades_vendidas,
    ROUND(SUM(total), 2) AS facturacion_bruta,
    ROUND(SUM(costo_comision), 2) AS costo_comisiones,
    ROUND(SUM(total_neto), 2) AS facturacion_neta,
    ROUND(AVG(total), 2) AS ticket_promedio
FROM ventas;

SELECT *
FROM vw_kpi_ventas;

-- =====================================================================================================================
-- Vista por vendedor
-- =====================================================================================================================

CREATE  OR REPLACE VIEW vw_ventas_por_vendedor AS
SELECT 
	provincia,
    ciudad,
	vendedor,
    COUNT(*) AS cantidad_ventas,
    SUM(cantidad) AS unidades_vendidas,
    ROUND(SUM(total), 2) AS facturacion_bruta,
    ROUND(SUM(costo_comision), 2) AS costo_comisiones,
    ROUND(SUM(total_neto), 2) AS facturacion_neta,
    ROUND(AVG(total), 2) AS ticket_promedio
FROM ventas
GROUP BY 
	provincia,
    ciudad,
    vendedor;

-- =====================================================================================================================
-- Comprobamos datos
-- =====================================================================================================================

SELECT *
FROM vw_ventas_por_vendedor
ORDER BY facturacion_neta DESC
LIMIT 10;

-- =====================================================================================================================
-- Vista mensual por vendedor
-- =====================================================================================================================

CREATE OR REPLACE VIEW vw_ventas_mensuales_vendedor AS
SELECT
	YEAR(fecha) AS anio,
	MONTH(fecha) AS mes_numero,
    provincia,
    ciudad,
	vendedor,
	COUNT(*) AS cantidad_ventas,
	SUM(cantidad) AS unidades_vendidas,
    ROUND(SUM(total), 2) AS facturacion_bruta,
    ROUND(SUM(costo_comision), 2) AS costo_comisiones,
    ROUND(SUM(total_neto), 2) AS facturacion_neta
FROM ventas
GROUP BY 
	YEAR(fecha),
    MONTH(fecha),
    provincia,
    ciudad,
    vendedor;
    
-- =====================================================================================================================
-- Visualizamos los datos
-- =====================================================================================================================

SELECT *
FROM vw_ventas_mensuales_vendedor
ORDER BY anio, mes_numero, facturacion_neta DESC
LIMIT 20;

-- =====================================================================================================================
-- Vista por productos
-- =====================================================================================================================

CREATE OR REPLACE VIEW vw_ventas_por_producto AS
SELECT 
	categoria,
    producto,
    COUNT(*) AS cantidad_ventas,
    SUM(cantidad) AS unidades_vendidas,
    ROUND(SUM(subtotal), 2) AS subtotal_ventas,
    ROUND(SUM(iva), 2) AS iva_ventas,
    ROUND(SUM(total), 2) AS facturacion_bruta,
    ROUND(SUM(costo_comision), 2) AS costo_comisiones,
    ROUND(SUM(total_neto), 2) AS facturacion_neta,
    ROUND(AVG(precio_unitario), 2) AS precio_promedio
FROM ventas
GROUP BY
	categoria,
    producto;
    
-- =====================================================================================================================
-- Testeamos
-- =====================================================================================================================

SELECT *
FROM vw_ventas_por_producto
ORDER BY facturacion_neta DESC;

-- =====================================================================================================================
-- Vista por categoria
-- =====================================================================================================================

CREATE OR REPLACE VIEW vw_ventas_por_categoria AS
SELECT
	categoria,
    COUNT(*) AS cantidad_ventas,
    SUM(cantidad) AS unidades_vendidas,
    ROUND(SUM(subtotal), 2) AS subtotal_ventas,
    ROUND(SUM(iva), 2) AS iva_ventas,
    ROUND(SUM(total), 2) AS facturacion_bruta,
    ROUND(SUM(costo_comision), 2) AS costo_comisiones,
    ROUND(SUM(total_neto), 2) AS facturacion_neta,
    ROUND(AVG(total), 2) AS ticket_promedio
FROM ventas
GROUP BY categoria;

-- =====================================================================================================================
-- Testeamos
-- =====================================================================================================================

SELECT *
FROM vw_ventas_por_categoria
ORDER BY facturacion_neta DESC;

-- =====================================================================================================================
-- Métodos de pago y comisiones
-- =====================================================================================================================

CREATE OR REPLACE VIEW vw_comisiones_por_metodo_pago AS
SELECT 
	metodo_pago,
    COUNT(*) AS cantidad_ventas,
    SUM(cantidad) AS unidades_vendidas,
    ROUND(SUM(total), 2) AS facturacion_bruta,
    ROUND(SUM(costo_comision), 2) AS costo_comisiones,
    ROUND(SUM(total_neto), 2) AS facturacion_neta,
    ROUND(AVG(comision_pct), 4) AS comision_promedio,
    ROUND(AVG(total), 2) AS ticket_promedio
FROM ventas
GROUP BY metodo_pago;

-- =====================================================================================================================
-- Testeamos
-- =====================================================================================================================

SELECT *
FROM vw_comisiones_por_metodo_pago
ORDER BY costo_comisiones DESC;

-- =====================================================================================================================
-- Vista mensual
-- =====================================================================================================================

CREATE OR REPLACE VIEW vw_comisiones_mensuales_metodo_pago AS
SELECT
	YEAR(fecha) AS anio,
    MONTH(fecha) AS mes_numero,
    metodo_pago,
    COUNT(*) AS cantidad_ventas,
    ROUND(SUM(total), 2) AS facturacion_bruta,
    ROUND(SUM(costo_comision), 2) AS costo_comisiones,
    ROUND(SUM(total_neto), 2) AS facturacion_neta
FROM ventas
GROUP BY
	YEAR(fecha),
    MONTH(fecha),
    metodo_pago;
    
-- =====================================================================================================================
-- Testeamos
-- =====================================================================================================================

SELECT *
FROM vw_comisiones_mensuales_metodo_pago
ORDER BY 
	anio,
    mes_numero,
    costo_comisiones
    DESC;
    
-- =====================================================================================================================
-- Vista general por proveedor
-- =====================================================================================================================

CREATE OR REPLACE VIEW vw_compras_por_proveedor AS
SELECT 
	proveedor,
    COUNT(*) AS cantidad_pedidos,
    ROUND(SUM(subtotal), 2) AS subtotal_compras,
    ROUND(SUM(iva), 2) AS iva_compras,
    ROUND(SUM(percepcion_iva), 2) AS percepcion_iva,
    ROUND(SUM(iibb), 2) AS iibb,
    ROUND(SUM(costo_envio), 2) AS costo_envio_total,
    ROUND(SUM(total_pedidos), 2) AS total_compras
FROM pedidos
GROUP BY proveedor;

-- =====================================================================================================================
-- Testeamos
-- =====================================================================================================================

SELECT * 
FROM vw_compras_por_proveedor
ORDER BY total_compras DESC;

-- =====================================================================================================================
-- Vista de Estados de Pago
-- =====================================================================================================================

CREATE OR REPLACE VIEW vw_pagos_proveedores_estado AS
SELECT 
	estado_pago,
    COUNT(*) AS cantidad_pedidos,
    ROUND(SUM(total_pedidos), 2) AS total_pedidos
FROM pedidos
GROUP BY estado_pago;

-- =====================================================================================================================
-- Testeamos
-- =====================================================================================================================

SELECT *
FROM vw_pagos_proveedores_estado 
ORDER BY total_pedidos DESC;

-- =====================================================================================================================
-- Generamos la vista por proveedor + sus estados de pago 
-- =====================================================================================================================

CREATE OR REPLACE VIEW vw_deuda_proveedores AS
SELECT
	proveedor, 
    estado_pago,
    COUNT(*) AS cantidad_pedidos,
    ROUND(SUM(total_pedidos), 2) AS total_pedidos
FROM pedidos
GROUP BY 
	proveedor,
    estado_pago;
    
-- =====================================================================================================================
-- Testeamos
-- =====================================================================================================================

SELECT *
FROM vw_deuda_proveedores
ORDER BY proveedor, total_pedidos DESC;

-- =====================================================================================================================
-- Generamos resumen de inventario por producto y depósito
-- =====================================================================================================================

CREATE OR REPLACE VIEW vw_inventario_producto_deposito AS
SELECT
	deposito,
    proveedor,
    producto,
    ROUND(AVG(stock), 2) AS stock_promedio,
    MIN(stock) AS stock_minimo_registrado,
    MAX(stock) AS stock_maximo_registrado,
    MAX(stock_minimo) AS stock_minimo_definido,
    MAX(stock_maximo) AS stock_maximo_definido
FROM inventario_historico
GROUP BY
	deposito,
    proveedor,
    producto;
    
-- =====================================================================================================================
-- Testeamos
-- =====================================================================================================================

SELECT *
FROM vw_inventario_producto_deposito
ORDER BY stock_promedio ASC;

-- =====================================================================================================================
-- Generamos las alertas por stock bajo/quiebre de stock
-- =====================================================================================================================

CREATE OR REPLACE VIEW vw_alertas_stock_bajo AS
SELECT 
	fecha,
    deposito,
    proveedor,
    producto,
    stock,
    stock_minimo,
    stock_maximo
FROM inventario_historico
WHERE stock <= stock_minimo;

-- =====================================================================================================================
-- Testeamos
-- =====================================================================================================================

SELECT *
FROM vw_alertas_stock_bajo
ORDER BY fecha, deposito, producto;

-- =====================================================================================================================
-- Generamos un reporte de cuántas veces ocurrió cada alerta de stock bajo
-- =====================================================================================================================

CREATE OR REPLACE VIEW vw_alertas_stock_resumen AS
SELECT
	deposito,
    proveedor,
    producto,
    COUNT(*) AS cantidad_alertas,
    MIN(fecha) AS primera_alerta,
    MAX(fecha) AS ultima_alerta,
    ROUND(AVG(stock), 2) AS stock_promedio_en_alerta
FROM vw_alertas_stock_bajo
GROUP BY
	deposito,
    proveedor,
    producto;
    
-- =====================================================================================================================
-- Testeamos
-- =====================================================================================================================

SELECT *
FROM vw_alertas_stock_resumen
ORDER BY cantidad_alertas DESC;

