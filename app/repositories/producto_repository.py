"""Repositorio JSON para la entidad Producto.

El repositorio implementa el patron Repository/DAO: centraliza el acceso al
archivo `productos.json` y oculta los detalles de persistencia al controlador.
Si en el futuro se cambia JSON por una base de datos, el controlador no tendria
que conocer ese cambio.
"""

from __future__ import annotations

import json
from json import JSONDecodeError
from pathlib import Path
from typing import Any, Dict, List, Optional

from app.models.producto import Producto


class ProductoRepositoryError(Exception):
    """Error especifico para problemas de almacenamiento de productos."""


class ProductoRepository:
    """DAO responsable de guardar y recuperar productos desde un archivo JSON."""

    def __init__(self, ruta_archivo: str | Path | None = None) -> None:
        ruta_default = Path(__file__).resolve().parents[1] / "data" / "productos.json"
        self.ruta_archivo = Path(ruta_archivo) if ruta_archivo else ruta_default
        self._asegurar_archivo()

    def _asegurar_archivo(self) -> None:
        """Crea la carpeta y el archivo JSON si aun no existen."""
        try:
            self.ruta_archivo.parent.mkdir(parents=True, exist_ok=True)
            if not self.ruta_archivo.exists():
                self.ruta_archivo.write_text("[]", encoding="utf-8")
        except OSError as error:
            raise ProductoRepositoryError(
                f"No se pudo preparar el archivo de datos: {error}"
            ) from error

    def _leer_datos(self) -> List[Dict[str, Any]]:
        """Lee el contenido crudo del JSON y valida que sea una lista."""
        try:
            contenido = self.ruta_archivo.read_text(encoding="utf-8").strip()
            if not contenido:
                return []

            datos = json.loads(contenido)
            if not isinstance(datos, list):
                raise ProductoRepositoryError(
                    "El archivo productos.json debe contener una lista."
                )
            return datos
        except JSONDecodeError as error:
            raise ProductoRepositoryError(
                "El archivo productos.json tiene un formato JSON invalido."
            ) from error
        except OSError as error:
            raise ProductoRepositoryError(
                f"No se pudo leer el archivo de datos: {error}"
            ) from error

    def _escribir_datos(self, datos: List[Dict[str, Any]]) -> None:
        """Escribe los datos en JSON con indentacion legible."""
        try:
            self.ruta_archivo.write_text(
                json.dumps(datos, indent=4, ensure_ascii=False),
                encoding="utf-8",
            )
        except OSError as error:
            raise ProductoRepositoryError(
                f"No se pudo escribir el archivo de datos: {error}"
            ) from error

    def _obtener_siguiente_id(self, productos: List[Producto]) -> int:
        """Genera un id incremental basado en el mayor id guardado."""
        if not productos:
            return 1
        return max(producto.id for producto in productos) + 1

    def obtener_todos(self) -> List[Producto]:
        """Devuelve todos los productos almacenados."""
        productos = []
        for datos in self._leer_datos():
            productos.append(Producto.from_dict(datos))
        return productos

    def obtener_por_id(self, producto_id: int) -> Optional[Producto]:
        """Busca un producto por id. Retorna None si no existe."""
        for producto in self.obtener_todos():
            if producto.id == producto_id:
                return producto
        return None

    def crear(self, nombre: str, precio: float, stock: int) -> Producto:
        """Crea y persiste un producto nuevo."""
        productos = self.obtener_todos()
        nuevo_producto = Producto(
            id=self._obtener_siguiente_id(productos),
            nombre=nombre,
            precio=precio,
            stock=stock,
        )
        productos.append(nuevo_producto)
        self._escribir_datos([producto.to_dict() for producto in productos])
        return nuevo_producto

    def actualizar(
        self,
        producto_id: int,
        nombre: str | None = None,
        precio: float | None = None,
        stock: int | None = None,
    ) -> Optional[Producto]:
        """Actualiza un producto existente. Retorna None si no se encuentra."""
        productos = self.obtener_todos()

        for producto in productos:
            if producto.id == producto_id:
                producto.actualizar(nombre=nombre, precio=precio, stock=stock)
                self._escribir_datos([item.to_dict() for item in productos])
                return producto

        return None

    def eliminar(self, producto_id: int) -> bool:
        """Elimina un producto por id. Retorna True si fue eliminado."""
        productos = self.obtener_todos()
        productos_filtrados = [
            producto for producto in productos if producto.id != producto_id
        ]

        if len(productos_filtrados) == len(productos):
            return False

        self._escribir_datos([producto.to_dict() for producto in productos_filtrados])
        return True

