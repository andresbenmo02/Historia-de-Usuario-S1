continuar = "si"
while continuar.lower() == "si":
    nombre = input("Ingrese el nombre del producto: ")
    
    precio = float(input("Ingrese el precio del producto: "))
    if precio < 0:
        print("Error: El precio no puede ser negativo.")
        
    cantidad = int(input("Ingrese la cantidad del producto: "))
    if cantidad < 0:
        print("Error: La cantidad no puede ser negativa.")
    costo_total = precio * cantidad
    print("\n--- Resultado ---")
    print(f"Producto: {nombre} | Precio: {precio} | Cantidad: {cantidad} | Total: {costo_total}")
    continuar = input("Quieres otro producto (si/no): ")