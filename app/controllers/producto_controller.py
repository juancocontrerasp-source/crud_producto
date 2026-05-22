"""Controlador de productos.

El controlador contiene la logica de aplicacion: recibe datos desde la vista,
coordina las operaciones con el repositorio y devuelve resultados entendibles.
No conoce detalles de consola ni detalles internos del archivo JSON.
"""

from __future__ import annotations

from typing import List, Optional

from app.models.producto import Producto
from app.repositories.producto_repository import ProductoRepository


class ProductoController:
    """Intermediario entre la vista y el repositorio."""

    def __init__(self, repository: ProductoRepository) -> None:
        self.repository = repository

    @staticmethod
    def _validar_id(producto_id: int) -> int:
        """Valida el id antes de enviarlo al repositorio."""
        if isinstance(producto_id, bool) or not isinstance(producto_id, int):
            raise ValueError("El id debe ser un numero entero.")
        if producto_id <= 0:
            raise ValueError("El id debe ser mayor que cero.")
        return producto_id

    def crear_producto(self, nombre: str, precio: float, stock: int) -> Producto:
        """Crea un producto usando el repositorio configurado."""
        return self.repository.crear(nombre=nombre, precio=precio, stock=stock)

    def listar_productos(self) -> List[Producto]:
        """Obtiene todos los productos disponibles."""
        return self.repository.obtener_todos()

    def buscar_producto(self, producto_id: int) -> Optional[Producto]:
        """Busca un producto por id."""
        producto_id = self._validar_id(producto_id)
        return self.repository.obtener_por_id(producto_id)

    def actualizar_producto(
        self,
        producto_id: int,
        nombre: str | None = None,
        precio: float | None = None,
        stock: int | None = None,
    ) -> Producto:
        """Actualiza un producto y reporta error si no existe."""
        producto_id = self._validar_id(producto_id)
        producto_actualizado = self.repository.actualizar(
            producto_id=producto_id,
            nombre=nombre,
            precio=precio,
            stock=stock,
        )

        if producto_actualizado is None:
            raise ValueError(f"No existe un producto con id {producto_id}.")
        return producto_actualizado

    def eliminar_producto(self, producto_id: int) -> bool:
        """Elimina un producto y reporta error si no existe."""
        producto_id = self._validar_id(producto_id)
        eliminado = self.repository.eliminar(producto_id)

        if not eliminado:
            raise ValueError(f"No existe un producto con id {producto_id}.")
        return True

