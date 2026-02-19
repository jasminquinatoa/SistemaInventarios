# Se importa la clase Producto para trabajar con objetos de tipo Producto
import os
from modelos.producto import Producto

# Clase Inventario
# Esta clase se encarga de gestionar los productos del inventario
class Inventario:
    def __init__(self, archivo="inventario.txt"):
        self.productos = []       # Lista de productos
        self.archivo = archivo    # Archivo donde se guarda el inventario
        self.cargar_desde_archivo()  # Cargar productos desde archivo al iniciar):
        
     # Método para guardar productos en el archivo
    def guardar_en_archivo(self):
        try:
            with open(self.archivo, "w", encoding="utf-8") as f:
                for p in self.productos:
                    f.write(f"{p.get_id()},{p.get_nombre()},{p.get_cantidad()},{p.get_precio()}\n")
            print("Inventario guardado correctamente en el archivo.")
        except PermissionError:
            print("Error: No tienes permisos para guardar el archivo.")
        except Exception as e:
            print(f"Error al guardar el inventario: {e}")

    # Método para cargar productos desde el archivo
    def cargar_desde_archivo(self):
        if not os.path.exists(self.archivo):
            open(self.archivo, "w", encoding="utf-8").close()
            return
        try:
            with open(self.archivo, "r", encoding="utf-8") as f:
                for linea in f:
                    try:
                        id_producto, nombre, cantidad, precio = linea.strip().split(",")
                        producto = Producto(id_producto, nombre, int(cantidad), float(precio))
                        self.productos.append(producto)
                    except ValueError:
                        print(f"Línea inválida ignorada: {linea.strip()}")
            print("Productos cargados:", len(self.productos))
        except PermissionError:
            print("Error: No tienes permisos para leer el archivo.")
        except Exception as e:
            print(f"Error al cargar el inventario: {e}")




        

        
        

    def añadir_producto(self, producto):
        # Método para añadir un nuevo producto al inventario
        # Se valida que el ID no esté repetido
        for p in self.productos:
            if p.get_id() == producto.get_id():
                

        

                for p in self.productos:
                 if p.get_id() == producto.get_id():
                  print("Error: ya existe un producto con ese ID.")
                return False

        self.productos.append(producto)
        self.guardar_en_archivo()
        print("Producto añadido correctamente.")
        return True


 


    
    

    def eliminar_producto(self, id_producto):
        # Método para eliminar un producto usando su ID
        for p in self.productos:
         if p.get_id() == id_producto:
            self.productos.remove(p)

            #  Guardar cambios en el archivo
            self.guardar_en_archivo()

            print("Producto eliminado correctamente.")
            return True

        print("Producto no encontrado.")
        return False

    def actualizar_producto(self, id_producto, cantidad=None, precio=None):
        # Método para actualizar la cantidad o el precio de un producto
        for p in self.productos:
            if p.get_id() == id_producto:
                if cantidad is not None:
                    p.set_cantidad(cantidad)
                if precio is not None:
                    p.set_precio(precio)
                self.guardar_en_archivo()
                print("Producto actualizado correctamente.")
                return True

        print("Producto no encontrado.")
        return False

    def buscar_producto(self, nombre):
        # Método para buscar productos por nombre
        # Permite coincidencias parciales y no distingue mayúsculas
        resultados = []
        for p in self.productos:
            if nombre.lower() in p.get_nombre().lower():
                resultados.append(p)
        return resultados

    def listar_productos(self):
        # Método para mostrar todos los productos del inventario
        if not self.productos:
            print("El inventario está vacío.")
        else:
            for p in self.productos:
                print(p)