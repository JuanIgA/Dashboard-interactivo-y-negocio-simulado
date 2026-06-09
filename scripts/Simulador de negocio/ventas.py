from faker import Faker
import random
import datetime

# Generador de datos ficticios en español
fake = Faker("es_AR")


def generar_ventas(
    provincias,
    ciudades,
    vendedores,
    productos,
    cantidad_ventas=10000
):
    """
    Genera ventas simuladas ordenadas cronológicamente.
    """

    ventas_generadas = []

    # ---------------------------------------------------------------
    # Generación de ventas aleatorias
    # ---------------------------------------------------------------
    for _ in range(cantidad_ventas):

        # Fecha aleatoria dentro del año 2025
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

    # ---------------------------------------------------------------
    # Ordenamos las ventas por fecha (simulación real de tiempo)
    # ---------------------------------------------------------------
    ventas_generadas.sort(key=lambda v: v["fecha"])

    return ventas_generadas