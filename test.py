# Crear un diccionario donde la clave sea la categoría y el valor una lista de productos.
# Obtener un conjunto de productos agotados.
# Generar una tupla con los productos cuyo stock sea menor a 5.
# Calcular el total de productos por categoría

inventario = [
    {"producto": "Laptop", "categoria": "Electrónica", "stock": 5},
    {"producto": "Mouse", "categoria": "Electrónica", "stock": 25},
    {"producto": "Silla", "categoria": "Muebles", "stock": 2},
    {"producto": "Escritorio", "categoria": "Muebles", "stock": 0}
]

categorias = {}
agotados = set()
stock_bajo = []
total_categoria = {}


for item in inventario:
    producto = item["producto"]
    categoria = item["categoria"]
    stock = item["stock"]

   
    if categoria not in categorias:
        categorias[categoria] = []
    categorias[categoria].append(producto)

  
    if stock == 0:
        agotados.add(producto)

    
    if stock < 5:
        stock_bajo.append(producto)

    
    total_categoria[categoria] = total_categoria.get(categoria, 0) + 1

stock_bajo = tuple(stock_bajo)

print(f"RESULTADOS")

print(f"Productos por categoría:")
for cat, prods in categorias.items():
    print(cat, ":", prods)

print(f"Productos agotados:")
print(agotados)

print(f"Productos con stock menor a 5:")
print(stock_bajo)

print(f"Total de productos por categoría:")
for cat, total in total_categoria.items():
    print(cat, "=", total)
