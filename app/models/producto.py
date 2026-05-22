"""Modelo de dominio para la entidad Producto.

Este modulo contiene una clase sencilla, enfocada en representar el estado de
un producto y validar sus reglas basicas de negocio. Mantener estas reglas en
el modelo ayuda a que el resto de la aplicacion trabaje siempre con datos
consistentes.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Dict


@dataclass
class Producto:
    """Representa un producto del inventario.

    La clase usa `dataclass` para evitar codigo repetitivo, pero conserva
    validaciones explicitas en `__post_init__`. Esto permite explicar con
    claridad que un producto no puede existir con datos invalidos.
    """

    id: int
    nombre: str
    precio: float
    stock: int

    def __post_init__(self) -> None:
        """Valida y normaliza los datos despues de crear el objeto."""
        self.id = self._validar_id(self.id)
        self.nombre = self._validar_nombre(self.nombre)
        self.precio = self._validar_precio(self.precio)
        self.stock = self._validar_stock(self.stock)

    @staticmethod
    def _validar_id(valor: Any) -> int:
        """Valida que el id sea un entero positivo."""
        if isinstance(valor, bool) or not isinstance(valor, int):
            raise ValueError("El id debe ser un numero entero.")
        if valor <= 0:
            raise ValueError("El id debe ser mayor que cero.")
        return valor

    @staticmethod
    def _validar_nombre(valor: Any) -> str:
        """Valida que el nombre tenga contenido util."""
        if not isinstance(valor, str):
            raise ValueError("El nombre debe ser texto.")

        nombre_limpio = valor.strip()
        if not nombre_limpio:
            raise ValueError("El nombre no puede estar vacio.")
        if len(nombre_limpio) > 100:
            raise ValueError("El nombre no puede superar 100 caracteres.")
        return nombre_limpio

    @staticmethod
    def _validar_precio(valor: Any) -> float:
        """Valida que el precio sea numerico y no negativo."""
        if isinstance(valor, bool) or not isinstance(valor, (int, float)):
            raise ValueError("El precio debe ser un numero.")

        precio = float(valor)
        if precio < 0:
            raise ValueError("El precio no puede ser negativo.")
        return round(precio, 2)

    @staticmethod
    def _validar_stock(valor: Any) -> int:
        """Valida que el stock sea un entero no negativo."""
        if isinstance(valor, bool) or not isinstance(valor, int):
            raise ValueError("El stock debe ser un numero entero.")
        if valor < 0:
            raise ValueError("El stock no puede ser negativo.")
        return valor

    def actualizar(
        self,
        nombre: str | None = None,
        precio: float | int | None = None,
        stock: int | None = None,
    ) -> None:
        """Actualiza campos del producto aplicando las mismas validaciones.

        Los parametros opcionales permiten modificar solo los datos que el
        usuario realmente desea cambiar.
        """
        if nombre is not None:
            self.nombre = self._validar_nombre(nombre)
        if precio is not None:
            self.precio = self._validar_precio(precio)
        if stock is not None:
            self.stock = self._validar_stock(stock)

    def to_dict(self) -> Dict[str, Any]:
        """Convierte el producto a diccionario para persistirlo en JSON."""
        return {
            "id": self.id,
            "nombre": self.nombre,
            "precio": self.precio,
            "stock": self.stock,
        }

    @classmethod
    def from_dict(cls, datos: Dict[str, Any]) -> "Producto":
        """Crea un producto a partir de datos leidos desde JSON."""
        try:
            return cls(
                id=datos["id"],
                nombre=datos["nombre"],
                precio=datos["precio"],
                stock=datos["stock"],
            )
        except KeyError as error:
            campo = error.args[0]
            raise ValueError(f"Falta el campo obligatorio: {campo}.") from error

