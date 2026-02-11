# Archivo principal del sistema
# Desde aquí se ejecuta el sistema de gestión de inventarios

from modelos.producto import Producto
from servicios.inventario import Inventario

def mostrar_menu():
    # Función que muestra el menú de opciones en consola
    print("\n===== SISTEMA DE GESTIÓN DE INVENTARIOS =====")
    print("1. Añadir producto")
    print("2. Eliminar producto")
    print("3. Actualizar producto")
    print("4. Buscar producto")
    print("5. Listar inventario")
    print("6. Salir")
    return input("Seleccione una opción: ")

def main():
    # Se crea el objeto inventario
    inventario = Inventario()

    # Ciclo principal del programa
    while True:
        opcion = mostrar_menu()

        if opcion == "1":
            # Añadir un nuevo producto
            id_producto = input("Ingrese ID del producto: ")
            nombre = input("Ingrese nombre del producto: ")
            cantidad = int(input("Ingrese cantidad: "))
            precio = float(input("Ingrese precio: "))
            producto = Producto(id_producto, nombre, cantidad, precio)
            inventario.añadir_producto(producto)

        elif opcion == "2":
            # Eliminar un producto por ID
            id_producto = input("Ingrese ID del producto a eliminar: ")
            inventario.eliminar_producto(id_producto)

        elif opcion == "3":
            # Actualizar cantidad o precio de un producto
            id_producto = input("Ingrese ID del producto a actualizar: ")
            cantidad = input("Ingrese nueva cantidad (dejar vacío si no cambia): ")
            precio = input("Ingrese nuevo precio (dejar vacío si no cambia): ")

            cantidad = int(cantidad) if cantidad else None
            precio = float(precio) if precio else None

            inventario.actualizar_producto(id_producto, cantidad, precio)

        elif opcion == "4":
            # Buscar productos por nombre
            nombre = input("Ingrese el nombre a buscar: ")
            resultados = inventario.buscar_producto(nombre)

            if resultados:
                for p in resultados:
                    print(p)
            else:
                print("No se encontraron productos.")

        elif opcion == "5":
            # Mostrar todos los productos del inventario
            inventario.listar_productos()

        elif opcion == "6":
            # Salir del sistema
            print("Saliendo del sistema...")
            break

        else:
            # Opción inválida
            print("Opción no válida. Intente nuevamente.")

# Punto de inicio del programa
if __name__ == "__main__":
    main()