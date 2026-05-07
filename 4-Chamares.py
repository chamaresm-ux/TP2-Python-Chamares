# Ejercicio 4: Filtro de inventario usando filter

productos = [
    {"nombre": "Resistencia", "stock": 50},
    {"nombre": "Capacitor", "stock": 5},
    {"nombre": "Diodo", "stock": 12},
    {"nombre": "Transistor", "stock": 8}
]

productos_bajo_stock = list(filter(lambda producto: producto["stock"] < 10, productos))

print(productos_bajo_stock)

#filter recorre una lista y deja solamente los elementos que cumplen una condición