import os

ventas = []


def registrar_venta():
    producto = input("Nombre del producto: ")
    precio = float(input("Precio del producto: "))
    cantidad = int(input("Cantidad vendida: "))

    venta = {
        "producto": producto,
        "precio": precio,
        "cantidad": cantidad,
        "total": precio * cantidad
    }

    ventas.append(venta)
    print("Venta registrada correctamente.")


def ver_ventas():
    if not ventas:
        print("No hay ventas registradas.")
    else:
        for venta in ventas:
            print("Producto:", venta["producto"])
            print("Precio: $", venta["precio"])
            print("Cantidad:", venta["cantidad"])
            print("Total: $", venta["total"])
            print("------------------------")


def ver_total():
    total = 0

    for venta in ventas:
        total += venta["total"]

    print("Total de ventas: $", total)


while True:

    os.system("cls")

    print("--- FIT STORE ---")
    print("1. Registrar venta")
    print("2. Ver ventas")
    print("3. Ver total de ventas")
    print("4. Salir")

    opcion = input("Selecciona una opción: ")

    if opcion == "1":
        registrar_venta()

    elif opcion == "2":
        ver_ventas()

    elif opcion == "3":
        ver_total()

    elif opcion == "4":
        print("Hasta luego.")
        break

    else:
        print("Opción no válida.")

    input("\nPresiona Enter para continuar...")