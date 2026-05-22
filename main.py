"""Punto de entrada de la aplicacion CRUD de productos."""

from app.controllers.producto_controller import ProductoController
from app.repositories.producto_repository import ProductoRepository
from app.views.menu import MenuProducto


def main() -> None:
    """Configura las dependencias e inicia la interfaz de consola."""
    repository = ProductoRepository()
    controller = ProductoController(repository)
    menu = MenuProducto(controller)
    menu.ejecutar()


if __name__ == "__main__":
    main()

