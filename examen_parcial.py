from collections import deque


def mostrar_menu():
    print("\nGESTIÓN DE INVENTARIO")
    print("1. Gestionar entrada de productos")
    print("2. Gestionar salida de productos")
    print("3. Verificar disponibilidad de productos")
    print("4. Verificar estado del almacén")
    print("5. Transferir productos entre estanterías")
    print("6. Mostrar inventario completo")
    print("0. Salir")


def inicializar_estructuras():
    # Inventario inicial vacío
    inventario = {}

    # Cola (FIFO)
    cola_movimientos = deque()

    # Pila (LIFO)
    pila_historial = []

    # Grafo de estanterías
    grafo_estanterias = {
        "Estantería A": ["Estantería B"],
        "Estantería B": ["Estantería A", "Estantería C"],
        "Estantería C": ["Estantería B", "Estantería D"],
        "Estantería D": ["Estantería C", "Estantería E"],
        "Estantería E": ["Estantería D", "Estantería F"],
        "Estantería F": ["Estantería E", "Estantería G"],
        "Estantería G": ["Estantería F", "Estantería H"],
        "Estantería H": ["Estantería G", "Estantería I"],
        "Estantería I": ["Estantería H", "Estantería J"],
        "Estantería J": ["Estantería I", "Estantería K"],
        "Estantería K": ["Estantería J", "Estantería L"],
        "Estantería L": ["Estantería K", "Estantería M"],
        "Estantería M": ["Estantería L", "Estantería N"],
        "Estantería N": ["Estantería M", "Estantería O"],
        "Estantería O": ["Estantería N", "Estantería P"],
        "Estantería P": ["Estantería O", "Estantería Q"],
        "Estantería Q": ["Estantería P", "Estantería R"],
        "Estantería R": ["Estantería Q"]
    }

    return inventario, cola_movimientos, pila_historial, grafo_estanterias


def gestionar_entrada_productos(inventario, cola_movimientos, pila_historial):
    nombre = input("Nombre del producto: ").strip()
    cantidad = int(input("Cantidad: "))
    precio = float(input("Precio: "))
    estanteria = input("Estantería: ").strip()

    nuevo_producto = {
        "nombre": nombre,
        "cantidad": cantidad,
        "precio": precio
    }

    if estanteria not in inventario:
        inventario[estanteria] = []

    inventario[estanteria].append(nuevo_producto)

    cola_movimientos.append(f"Entrada: {nombre}")
    pila_historial.append(f"Entrada: {nombre}")

    print("Producto agregado correctamente.")


def gestionar_salida_productos(inventario, cola_movimientos, pila_historial):
    nombre = input("Nombre del producto: ").strip()
    cantidad = int(input("Cantidad a retirar: "))

    for estanteria, lista_productos in inventario.items():
        for producto in lista_productos:
            if producto["nombre"].lower() == nombre.lower():

                if producto["cantidad"] < cantidad:
                    print("Error: cantidad insuficiente.")
                    return

                producto["cantidad"] -= cantidad

                cola_movimientos.append(f"Salida: {nombre}")
                pila_historial.append(f"Salida: {nombre}")

                print("Salida realizada correctamente.")
                return

    print("Error: producto no encontrado.")


def verificar_disponibilidad_productos(inventario):
    nombre = input("Nombre del producto: ").strip()

    for estanteria, lista_productos in inventario.items():
        for producto in lista_productos:
            if producto["nombre"].lower() == nombre.lower():
                print(f"Estantería: {estanteria}")
                print(f"Cantidad: {producto['cantidad']}")
                return

    print("Producto no disponible.")


def verificar_estado_almacen(inventario):
    total_unidades = 0
    valor_total = 0

    print("\nESTADO DEL ALMACÉN")

    for estanteria, lista_productos in inventario.items():
        print(f"\n{estanteria}")
        print(f"Nº productos: {len(lista_productos)}")

        for producto in lista_productos:
            print(f"- {producto['nombre']} | Cantidad: {producto['cantidad']} | Precio: {producto['precio']}")
            total_unidades += producto["cantidad"]
            valor_total += producto["cantidad"] * producto["precio"]

    print("\nRESUMEN")
    print(f"Total unidades: {total_unidades}")
    print(f"Valor total: {valor_total:.2f}")


def transferir_productos(inventario, grafo_estanterias, cola_movimientos, pila_historial):
    nombre = input("Nombre del producto: ").strip()
    cantidad = int(input("Cantidad: "))
    origen = input("Estantería origen: ").strip()
    destino = input("Estantería destino: ").strip()

    if origen not in inventario or destino not in inventario:
        print("Error: estantería no existe.")
        return

    if destino not in grafo_estanterias.get(origen, []):
        print("Error: estanterías no conectadas.")
        return

    producto_origen = None
    for producto in inventario[origen]:
        if producto["nombre"].lower() == nombre.lower():
            producto_origen = producto
            break

    if producto_origen is None:
        print("Error: producto no encontrado en origen.")
        return

    if producto_origen["cantidad"] < cantidad:
        print("Error: cantidad insuficiente.")
        return

    producto_origen["cantidad"] -= cantidad

    producto_destino = None
    for producto in inventario[destino]:
        if producto["nombre"].lower() == nombre.lower():
            producto_destino = producto
            break

    if producto_destino:
        producto_destino["cantidad"] += cantidad
    else:
        inventario[destino].append({
            "nombre": nombre,
            "cantidad": cantidad,
            "precio": producto_origen["precio"]
        })

    cola_movimientos.append(f"Transferencia: {nombre}")
    pila_historial.append(f"Transferencia: {nombre}")

    print("Transferencia realizada correctamente.")


def mostrar_inventario_completo(inventario):
    print("\nINVENTARIO COMPLETO")

    for estanteria, lista_productos in inventario.items():
        print(f"\n{estanteria}")
        for producto in lista_productos:
            print(f"- {producto['nombre']} | {producto['cantidad']} | {producto['precio']}")


def main():
    inventario, cola_movimientos, pila_historial, grafo_estanterias = inicializar_estructuras()

    while True:
        mostrar_menu()
        opcion = input("Opción: ").strip()

        if opcion == "1":
            gestionar_entrada_productos(inventario, cola_movimientos, pila_historial)

        elif opcion == "2":
            gestionar_salida_productos(inventario, cola_movimientos, pila_historial)

        elif opcion == "3":
            verificar_disponibilidad_productos(inventario)

        elif opcion == "4":
            verificar_estado_almacen(inventario)

        elif opcion == "5":
            transferir_productos(inventario, grafo_estanterias, cola_movimientos, pila_historial)

        elif opcion == "6":
            mostrar_inventario_completo(inventario)

        elif opcion == "0":
            print("Saliendo...")
            break

        else:
            print("Opción no válida.")


if __name__ == "__main__":
    main()