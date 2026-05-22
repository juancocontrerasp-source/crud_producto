"""Vista de consola para administrar productos.

La vista se limita a interactuar con el usuario: muestra opciones, solicita
datos y presenta mensajes. La logica de negocio vive en el controlador y el
acceso a datos vive en el repositorio.
"""

from __future__ import annotations

from app.controllers.producto_controller import ProductoController
from app.repositories.producto_repository import ProductoRepositoryError


class MenuProducto:
    """Menu de consola para ejecutar el CRUD completo."""

    def __init__(self, controller: ProductoController) -> None:
        self.controller = controller

    def ejecutar(self) -> None:
        """Inicia el ciclo principal del menu."""
        while True:
            self._mostrar_opciones()
            opcion = input("Seleccione una opcion: ").strip()

            try:
                if opcion == "1":
                    self._crear_producto()
                elif opcion == "2":
                    self._listar_productos()
                elif opcion == "3":
                    self._actualizar_producto()
                elif opcion == "4":
                    self._eliminar_producto()
                elif opcion == "5":
                    print("Saliendo del sistema...")
                    break
                else:
                    print("Opcion invalida. Intente nuevamente.")
            except (ValueError, ProductoRepositoryError) as error:
                print(f"Error: {error}")

    @staticmethod
    def _mostrar_opciones() -> None:
        """Muestra las acciones disponibles."""
        print("\n===== CRUD DE PRODUCTOS =====")
        print("1. Crear producto")
        print("2. Listar productos")
        print("3. Actualizar producto")
        print("4. Eliminar producto")
        print("5. Salir")

    @staticmethod
    def _leer_entero(mensaje: str) -> int:
        """Lee un numero entero desde consola."""
        try:
            return int(input(mensaje).strip())
        except ValueError as error:
            raise ValueError("Debe ingresar un numero entero valido.") from error

    @staticmethod
    def _leer_decimal(mensaje: str) -> float:
        """Lee un numero decimal desde consola."""
        try:
            return float(input(mensaje).strip())
        except ValueError as error:
            raise ValueError("Debe ingresar un numero valido.") from error

    def _crear_producto(self) -> None:
        """Solicita datos y crea un producto."""
        nombre = input("Nombre: ")
        precio = self._leer_decimal("Precio: ")
        stock = self._leer_entero("Stock: ")

        producto = self.controller.crear_producto(nombre, precio, stock)
        print(f"Producto creado con id {producto.id}.")

    def _listar_productos(self) -> None:
        """Muestra todos los productos guardados."""
        productos = self.controller.listar_productos()

        if not productos:
            print("No hay productos registrados.")
            return

        print("\nID | Nombre | Precio | Stock")
        print("-" * 40)
        for producto in productos:
            print(
                f"{producto.id} | {producto.nombre} | "
                f"${producto.precio:.2f} | {producto.stock}"
            )

    def _actualizar_producto(self) -> None:
        """Solicita datos y actualiza un producto existente."""
        producto_id = self._leer_entero("Id del producto a actualizar: ")
        producto_actual = self.controller.buscar_producto(producto_id)

        if producto_actual is None:
            raise ValueError(f"No existe un producto con id {producto_id}.")

        print("Presione Enter para conservar el valor actual.")
        nombre = input(f"Nombre [{producto_actual.nombre}]: ").strip()
        precio_texto = input(f"Precio [{producto_actual.precio}]: ").strip()
        stock_texto = input(f"Stock [{producto_actual.stock}]: ").strip()

        nuevo_nombre = nombre if nombre else None
        nuevo_precio = float(precio_texto) if precio_texto else None
        nuevo_stock = int(stock_texto) if stock_texto else None

        producto = self.controller.actualizar_producto(
            producto_id=producto_id,
            nombre=nuevo_nombre,
            precio=nuevo_precio,
            stock=nuevo_stock,
        )
        print(f"Producto actualizado: {producto.nombre}.")

    def _eliminar_producto(self) -> None:
        """Solicita un id y elimina el producto correspondiente."""
        producto_id = self._leer_entero("Id del producto a eliminar: ")
        self.controller.eliminar_producto(producto_id)
        print("Producto eliminado correctamente.")

