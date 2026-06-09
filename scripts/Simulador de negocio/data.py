from faker import Faker

fake = Faker("es_AR")

# Lista de provincias (23)
provincias = [
    "Buenos Aires","Córdoba","Santa Fe","Mendoza","Tucumán","Salta","Entre Ríos","Misiones","Corrientes","Chaco","Santiago del Estero","San Juan","Jujuy","Río Negro","Neuquén","Formosa","Chubut","San Luis","Catamarca","La Rioja","La Pampa","Santa Cruz","Tierra del Fuego"
]

# 3 ciudades por provincia
ciudades = {
    "Buenos Aires" : ["La Plata","Mar del Plata","Bahía Blanca"],
    "Córdoba" : ["Córdoba","Villa Carlos Paz","Río Cuarto"],
    "Santa Fe" : ["Rosario","Santa Fe","Rafaela"],
    "Mendoza" : ["Mendoza","San Rafael","Godoy Cruz"],
    "Tucumán" : ["San Miguel de Tucumán","Tafí Viejo","Yerba Buena"],
    "Salta" : ["Salta","Tartagal","Orán"],
    "Entre Ríos" : ["Paraná","Concordia","Gualeguaychú"],
    "Misiones" : ["Posadas","Eldorado","Oberá"],
    "Corrientes" : ["Corrientes","Goya","Paso de los Libres"],
    "Chaco" : [ "Resistencia","Sáenz Peña","Villa Ángela"],
    "Santiago del Estero" : ["Santiago del Estero","La Banda","Termas de Río Hondo"],
    "San Juan" : ["San Juan","Rawson","Pocito"],
    "Jujuy" : ["San Salvador de Jujuy","Palpalá","Perico"],
    "Río Negro" : ["Viedma","Bariloche","General Roca"],
    "Neuquén" : ["Neuquén","Cutral Có","Zapala"],
    "Formosa" : ["Formosa","Clorinda","Pirané"],
    "Chubut" : ["Rawson","Comodoro Rivadavia","Trelew"],
    "San Luis" : ["San Luis","Villa Mercedes","Merlo"],
    "Catamarca" : ["San Fernando del Valle","Belén","Andalgalá"],
    "La Rioja" : ["La Rioja","Chilecito","Aimogasta"],
    "La Pampa" : ["Santa Rosa","Toay","General Pico"],
    "Santa Cruz" : ["Río Gallegos","Caleta Olivia","El Calafate"],
    "Tierra del Fuego" : ["Ushuaia","Río Grande","Tolhuin"]
}

# 1 vendedor por ciudad
vendedores = {}

for provincia in provincias:
    
    for ciudad in ciudades[provincia]:
        
        vendedores[ciudad] = [
            fake.name(),
            fake.name(),
            fake.name()
        ]

# Categorías y productos
productos = {
    "Laptop" : {
        "categoria" : "Tecnología",
        "sku" : "T-0001",
        "costo_base" : 300,
        "precio_min": 800,
        "precio_max":1500,
        "proveedor": "Tech Distribuciones SA",
        "stock_min": 50,
        "stock_max" : 500
    },
    "Mouse" : {
        "categoria" : "Tecnología",
        "sku" : "T-0002",
        "costo_base" : 11.25,
        "precio_min": 30,
        "precio_max": 90,
        "proveedor": "Tech Distribuciones SA",
        "stock_min": 50,
        "stock_max" : 500
    },
    "Teclado" : {
        "categoria" : "Tecnología",
        "sku" : "T-0003",
        "costo_base" : 18.75,
        "precio_min": 50,
        "precio_max": 150,
        "proveedor": "Tech Distribuciones SA",
        "stock_min": 50,
        "stock_max" : 500
    },
    "Auriculares" : {
        "categoria" : "Tecnología",
        "sku" : "T-0004",
        "costo_base" : 37.5,
        "precio_min": 100,
        "precio_max": 230,
        "proveedor": "Tech Distribuciones SA",
        "stock_min": 50,
        "stock_max" : 500
    },
    "Silla" : {
        "categoria" : "Hogar",
        "sku" : "H-0001",
        "costo_base" : 30,
        "precio_min": 80,
        "precio_max": 300,
        "proveedor": "Hogar Interior SRL",
        "stock_min": 50,
        "stock_max" : 500
    },    
    "Mesa" : {
        "categoria" : "Hogar",
        "sku" : "H-0002",
        "costo_base" : 56.25,
        "precio_min": 150,
        "precio_max": 600,
        "proveedor": "Hogar Interior SRL",
        "stock_min": 50,
        "stock_max" : 500
    },
    "Escritorio" : {
        "categoria" : "Hogar",
        "sku" : "H-0003",
        "costo_base" : 75,
        "precio_min": 200,
        "precio_max": 800,
        "proveedor": "Hogar Interior SRL",
        "stock_min": 50,
        "stock_max" : 500
    },
    "Lampara" : {
        "categoria" : "Hogar",
        "sku" : "H-0004",
        "costo_base" : 7.5,
        "precio_min": 20,
        "precio_max": 150,
        "proveedor": "Hogar Interior SRL",
        "stock_min": 50,
        "stock_max" : 500
    }
}

proveedores = {
    "Tech Distribuciones SA": {
        "provincia" : "Buenos Aires",
        "costo_envio" : 15000,
        "dias_entrega" : 3,
        "iva_compra" : 0.21,
        "perc_iva" : 0.03,
        "iibb" : 0.05
    },
    
    "Hogar Interior SRL" : {
        "provincia" : "Córdoba",
        "costo_envio" : 30000,
        "dias_entrega" : 3,
        "iva_compra" : 0.21,
        "perc_iva" : 0.03,
        "iibb" : 0.05
    }
}

depositos = {

    "Centro": [
        "Buenos Aires",
        "Córdoba",
        "Santa Fe",
        "Entre Ríos",
        "La Pampa"
    ],

    "Norte": [
        "Salta",
        "Jujuy",
        "Tucumán",
        "Santiago del Estero",
        "Chaco",
        "Formosa",
        "Misiones",
        "Corrientes"
    ],

    "Cuyo": [
        "Mendoza",
        "San Juan",
        "San Luis",
        "La Rioja",
        "Catamarca"
    ],

    "Patagonia": [
        "Neuquén",
        "Río Negro",
        "Chubut",
        "Santa Cruz",
        "Tierra del Fuego"
    ]
}

metodos_pago_ventas = {
    "Efectivo" : {
        "comision" : 0.015,
        "probabilidad" : 0.20
    },
    
    "Tarjeta Debito" : {
        "comision" : 0.018,
        "probabilidad" : 0.25
    },
    
    "Tarjeta Credito" : {
        "comision" : 0.035,
        "probabilidad" : 0.30
    },
    
    "Transferencia" : {
        "comision" : 0.005,
        "probabilidad" : 0.15
    },
    
    "Mercado Pago" : {
        "comision" : 0.03,
        "probabilidad" : 0.10
    }
}

metodos_pago_proveedores = {
    "Transferencia Bancaria" : {
        "probabilidad" : 0.55
    },
    
    "Cheque" : {
        "probabilidad" : 0.25
    },
    
    "Cuenta Corriente" : {
        "probabilidad" : 0.20
    }
}

estado_pago_proveedores = {
    "Pagada" : 0.96,
    "Pendiente" : 0.01,
    "Vencida" : 0.03
}