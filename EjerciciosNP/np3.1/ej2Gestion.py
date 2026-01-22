from functools import reduce

# Inventario inicial
productos = {
    "laptop": {"precio": 850, "stock": 15, "categoria": "informatica"},
    "raton": {"precio": 25, "stock": 50, "categoria": "informatica"},
    "teclado": {"precio": 45, "stock": 30, "categoria": "informatica"},
    "monitor": {"precio": 200, "stock": 20, "categoria": "informatica"},
    "silla": {"precio": 150, "stock": 10, "categoria": "mobiliario"},
    "mesa": {"precio": 300, "stock": 5, "categoria": "mobiliario"}
}

def valor_total_inventario(productos):
    return reduce(lambda acc, producto: acc + productos[producto]["precio"] * productos[producto]["stock"], productos, 0)

print(valor_total_inventario(productos))

# Devuelve un diccionario con la cantidad de productos por categoria
def productos_por_categoria(productos, categoria):
    return {nombre: datos for nombre, datos in productos.items() if datos["categoria"] == categoria}

print(productos_por_categoria(productos, "informatica"))

def productos_bajo_stock(productos):
    return {nombre: datos["stock"] for nombre, datos in productos.items() if datos["stock"] < 20}

print(productos_bajo_stock(productos))

def actualizar_precios(productos, porcentaje):
    for nombre, datos in productos.items():
        datos["precio"] *= (1 + porcentaje/100)
    mas200 = list(filter(lambda x: x["precio"] > 200, productos.values()))
    return mas200

print(actualizar_precios(productos, 15))
