PORCENTAJE_DESCUENTO = 0.15
UMBRAL_PRECIO = 13000

def calcular_precio_final(producto):
    categoria, aplica_descuento, nombre, precio_base = producto

    if aplica_descuento == "Sí" and precio_base > UMBRAL_PRECIO:
        return precio_base * (1 - PORCENTAJE_DESCUENTO)
    else:
        return precio_base

def main():
    menu = [
        ["Bebidas", "Si", "Jugo natural", 12000],
        ["Entradas", "Sí", "Papas a la francesa", 20000],
        ["Platos fuertes", "Sí", "Lasaña Mixta", 45000],
        ["Postres", "No", "Brownie", 10000],
        ["Licores", "Sí", "Whisky", 180000],
        ["Adiciones", "No", "Queso fundido", 6000],
    ]

    print(f"{'Producto':<25} {'Precio base':>15} {'Precio final':>15}")
    print("-" * 59)

    for producto in menu:
        nombre = producto[2]
        precio_base = producto[3]
        precio_final = calcular_precio_final(producto)

        print(f"{nombre:<25} ${precio_base:>14,.0f} ${precio_final:>14,.0f}")

main()