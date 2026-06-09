# Simulador y Análisis de Datos de Negocio

## Descripción del proyecto

Este proyecto consiste en la creación de un simulador de datos de negocio desarrollado en Python, con el objetivo de generar información ficticia pero cercana a un escenario real. El simulador contempla datos relacionados con ventas, compras, proveedores, inventario, métodos de pago y rentabilidad.

Los datos generados fueron utilizados para construir un flujo de análisis completo. Primero se generó un reporte en Excel, tomando como referencia el concepto de un reporte comercial realista. Luego se exportaron archivos CSV, se cargaron los datos en MySQL y se crearon consultas y vistas analíticas. Finalmente, se desarrolló un dashboard interactivo en Power BI.

El proyecto busca representar un caso práctico similar al trabajo de un analista de datos, aplicando distintas herramientas en cada etapa: generación y preparación de datos a través de Python, validación, análisis y creación de vistas y consultas mediante MySQL, creación de métricas y visualización interactiva para facilitar la toma de decisiones a través de Power BI.

## Objetivo

El objetivo principal del proyecto es simular el comportamiento operativo y comercial de un negocio para analizar los principales aspectos de su operatoria.

Entre algunos de los puntos más interesantes que fueron analizados se incluyen:

- Facturación bruta y neta.
- Ventas mensuales, diarias, por producto, categoría, vendedor, ciudad y provincia.
- Análisis de costos y rentabilidad estimada.
- Costos y comisiones por método de pago.
- Estado de pagos a proveedores, incluyendo deudas pendientes y vencidas.
- Alertas de stock bajo y análisis de inventario.
- Compras por proveedor.
- Análisis geográfico mediante un mapa interactivo de Argentina.
- Análisis de desempeño por vendedor.
- Análisis de clientes con mayor facturación neta, frecuencia de compra y ticket promedio.

## Herramientas utilizadas

- Python: generación y modularización del simulador de datos.
- Excel/CSV: exportación del reporte comercial simulado (Excel) y generación de archivos base para el análisis (CSV).
- MySQL: almacenamiento, validación de datos y creación de vistas con fines analíticos.
- Power BI: construcción del dashboard interactivo.
- Power Query: limpieza, transformación y enriquecimiento de datos.
- DAX: creación de medidas específicas para el correcto análisis comercial.

## Estructura del proyecto

El proyecto está organizado en distintas carpetas y archivos para separar las etapas del flujo de trabajo:

- `scripts/Simulador de negocio/`: contiene los módulos de Python utilizados para generar el dataset, ventas, compras, pedidos, inventario, snapshot, exportaciones y el controlador.
- `outputs/`: contiene el reporte Excel generado por el simulador y otros archivos de salida.
- `outputs/csv/`: contiene los datasets exportados en formato CSV.
- `scripts/Analisis-visualizacion/tablas_negocio_simulado.sql`: contiene el script SQL utilizado para crear tablas, validar datos y generar vistas analíticas.
- `scripts/Analisis-visualizacion/Dashboard comercial.pbix`: contiene el dashboard interactivo desarrollado a partir de los datos cargados en MySQL.

## Flujo de trabajo

El flujo de trabajo del proyecto se desarrolló en las siguientes etapas:

1. Generación de datos simulados mediante Python.
2. Modularización del simulador para separar la base de datos inicial, controlador, ventas, compras, inventario, snapshots y exportaciones.
3. Exportación de los datos en formato Excel y CSV.
4. Carga de los archivos CSV en MySQL.
5. Creación de tablas, validaciones y vistas analíticas en SQL.
6. Conexión de Power BI con la base de datos MySQL.
7. Limpieza y enriquecimiento de datos mediante Power Query.
8. Creación de medidas en DAX para métricas exactas.
9. Diseño de un dashboard interactivo con filtros por región, provincia, ciudad, proveedor, depósito, producto y fecha.

## Dataset generado

El simulador genera distintos conjuntos de datos relacionados entre sí, con el objetivo de representar la operatoria comercial y logística de un negocio.

Los principales datasets generados, sobre los que se trabajó, son:

- `ventas.csv`: contiene el detalle de las ventas realizadas, donde se encuentran los detalles de fecha, ubicación, vendedor, cliente, producto, cantidad, importes, método de pago, comisión, total neto, entre otros.
- `pedidos.csv`: contiene la cabecera de los pedidos realizados a proveedores, donde se encuentran los detalles de fechas, depósito, factura, tipo de pedido, impuestos, costos, método de pago y estado de pago.
- `detalle_pedidos.csv`: contiene el detalle de los productos y costos incluidos en cada pedido realizado a proveedores.
- `inventario_historico.csv`: contiene capturas diarias del stock por depósito, proveedor y producto, permitiendo analizar evolución de inventario, stock promedio y alertas de stock bajo.

El dataset final permite analizar ventas, compras, inventario, pagos, costos, rentabilidad, clientes y vendedores desde distintas dimensiones, como fecha, producto, categoría, vendedor, región, provincia, ciudad, proveedor y depósito.

## Modelo de análisis

El modelo de análisis se construyó a partir de los datasets generados por el simulador desde Python y cargados en MySQL. Desde MySQL se crearon tablas base y vistas analíticas para facilitar las consultas y métricas de información comercial.

Las principales tablas utilizadas fueron:

- `ventas`: contiene el detalle de las ventas realizadas en el simulador.
- `pedidos`: contiene la información general de los pedidos realizados a proveedores generada en el simulador.
- `detalle_pedidos`: contiene el detalle de productos y costos incluidos en cada pedido.
- `inventario_historico`: contiene capturas diarias del stock por depósito, proveedor y producto.

A partir de estas tablas se generaron vistas orientadas al análisis de ventas, productos, categorías, vendedores, clientes, métodos de pago, estados de pago, comisiones, proveedores, deudas, inventario, entre otros.

En Power BI se realizaron transformaciones adicionales mediante Power Query, como corrección de texto, creación de regiones y dimensiones para segmentadores, adaptación de nombres de provincias para el mapa de Argentina, enriquecimiento del dataset con costos promedio por producto y otras transformaciones necesarias para adaptar los datos al modelo de análisis.

También se crearon medidas en DAX para analizar indicadores específicos, como porcentaje de comisión real, margen estimado, deuda pendiente, deuda vencida, deuda total no pagada, entre otras medidas.

## Dashboard en Power BI

El dashboard fue desarrollado en Power BI con el objetivo de permitir un análisis interactivo del negocio desde distintas perspectivas.

El reporte se organiza en distintas páginas:

- `Dashboard Comercial`: vista general con KPIs principales, mapa interactivo de Argentina, segmentadores por región y ciudad, facturación neta por categoría y producto, distribución de ventas por método de pago y top 5 de facturación neta por vendedor.
- `Ventas`: análisis temporal mensual y diario de ventas, productos más vendidos y participación neta por provincia y ciudad.
- `Rentabilidad`: análisis de rentabilidad estimada, costos estimados, margen por producto y rentabilidad por categoría.
- `Pagos y Comisiones`: análisis de ventas por métodos de pago, comisiones, ticket promedio y facturación neta por método de pago.
- `Stock y Proveedores`: análisis de compras por proveedor, KPIs de deudas a proveedores, estados de pago, evolución de stock histórico, stock promedio y alertas de stock bajo.
- `Vendedores`: análisis de desempeño comercial por vendedor.
- `Clientes`: análisis de clientes con mayor facturación, frecuencia de compra y ticket promedio.

El dashboard incluye segmentadores interactivos por región, provincia, ciudad, proveedor, depósito, producto y fecha, permitiendo explorar los datos desde distintos niveles de detalle.

## Principales métricas analizadas

Las principales métricas utilizadas en el dashboard fueron:

- Facturación bruta.
- Facturación neta.
- Cantidad de ventas por región, provincia, ciudad, vendedor, cliente y método de pago.
- Unidades vendidas.
- Ticket promedio por método de pago, vendedor y cliente.
- Porcentaje de comisión real.
- Facturación neta por producto, categoría, vendedor, cliente, región, provincia, ciudad y método de pago.
- Ventas mensuales y diarias.
- Productos más vendidos.
- Rentabilidad estimada.
- Rentabilidad por categorías.
- Margen estimado.
- Costo total estimado.
- Costo de producto vendido.
- Costo de comisión general y por método de pago.
- Ventas por método de pago.
- Porcentaje de comisión real por método de pago.
- Facturación sin IVA.
- Deuda pendiente, deuda vencida y deuda total no pagada.
- Compras por proveedor.
- Estados de pago a proveedores.
- Stock histórico por producto.
- Stock promedio por producto.
- Alertas de stock bajo.

## Capturas del dashboard

### Dashboard Comercial

![Dashboard Comercial](outputs/dashboard/dashboard-comercial.png)

### Dashboard Comercial con interacción

![Dashboard Comercial con interacción](outputs/dashboard/dashboard-comercial-interaccion.png)

### Ventas

![Ventas](outputs/dashboard/ventas.png)

### Rentabilidad

![Rentabilidad](outputs/dashboard/rentabilidad.png)

### Pagos y Comisiones

![Pagos y Comisiones](outputs/dashboard/pagos-y-comisiones.png)

### Stock y Proveedores

![Stock y Proveedores](outputs/dashboard/stock-y-proveedores.png)

### Vendedores

![Vendedores](outputs/dashboard/vendedores.png)

### Clientes

![Clientes](outputs/dashboard/clientes.png)

## Conclusiones

El proyecto permitió construir un flujo completo de análisis de datos, desde la generación de información simulada en formato de reporte de negocio, hasta la creación de un dashboard interactivo con métricas que agilizan la toma de decisiones del negocio.

A través del análisis realizado se evaluaron indicadores comerciales, financieros y operativos, con relevancia a las ventas, rentabilidad estimada, costos por método de pago, desempeño por vendedor, comportamiento de clientes, compras a proveedores, deudas, inventario y otros datos considerados relevantes para el análisis realizado.

El dashboard final permite explorar la información desde distintas perspectivas mediante filtros por región, provincia, ciudad, proveedor, depósito, producto y fecha. Esto facilita identificar patrones de ventas, productos relevantes, zonas con mayor facturación, métodos de pago más utilizados, desempeño de vendedores, clientes destacados, gestión de inventario y alertas relacionadas con stock, entre otras.

Este proyecto integra distintas etapas habituales del trabajo de un analista de datos: desde la generación y preparación de datos, validación, modelado, análisis SQL, transformación de datos en Power Query, creación de medidas exactas en DAX y la visualización en Power BI.

## Próximas mejoras

Algunas posibles mejoras futuras del proyecto son:

- Automatizar la carga y lectura de datos desde Python hacia MySQL y posteriormente hacia Power BI, convirtiéndolo en un modelo más flexible de importación, actualización y análisis de datos.
- Crear un modelo de datos más normalizado, incorporando tablas dimensión para clientes, productos, fechas y ubicaciones.
- Agregar métricas más avanzadas de inventario, como rotación de stock, días estimados de cobertura, puntos de reposición, entre otras métricas.
- Incorporar análisis de recurrencia de clientes.
- Crear un proceso de actualización automática diaria del dashboard.

## Cómo reproducir el proyecto

1. Ejecutar el simulador desde `scripts/Simulador de negocio/main.py`.
2. Revisar los archivos generados dentro de la carpeta `outputs`.
3. Importar los archivos CSV en MySQL.
4. Ejecutar el script SQL en la ruta `scripts/Analisis-visualizacion/tablas_negocio_simulado.sql`.
5. Abrir el archivo `.pbix` en Power BI y actualizar la conexión con MySQL para visualizar los datos.