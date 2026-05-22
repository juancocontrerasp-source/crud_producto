"""Pruebas unitarias para modelo, repositorio y controlador de productos."""

import json
import tempfile
import unittest
from pathlib import Path

from app.controllers.producto_controller import ProductoController
from app.models.producto import Producto
from app.repositories.producto_repository import (
    ProductoRepository,
    ProductoRepositoryError,
)


class ProductoModelTest(unittest.TestCase):
    """Pruebas enfocadas en las reglas del modelo Producto."""

    def test_producto_valido_normaliza_datos(self) -> None:
        producto = Producto(id=1, nombre="  Teclado  ", precio=120.555, stock=4)

        self.assertEqual(producto.nombre, "Teclado")
        self.assertEqual(producto.precio, 120.56)
        self.assertEqual(producto.stock, 4)

    def test_producto_rechaza_nombre_vacio(self) -> None:
        with self.assertRaises(ValueError):
            Producto(id=1, nombre="   ", precio=10, stock=1)

    def test_producto_rechaza_precio_negativo(self) -> None:
        with self.assertRaises(ValueError):
            Producto(id=1, nombre="Mouse", precio=-1, stock=1)

    def test_producto_rechaza_stock_negativo(self) -> None:
        with self.assertRaises(ValueError):
            Producto(id=1, nombre="Mouse", precio=10, stock=-1)

    def test_from_dict_rechaza_campos_faltantes(self) -> None:
        with self.assertRaises(ValueError):
            Producto.from_dict({"id": 1, "nombre": "Mouse", "precio": 10})


class ProductoRepositoryTest(unittest.TestCase):
    """Pruebas del DAO usando archivos temporales aislados."""

    def setUp(self) -> None:
        self.temp_dir = tempfile.TemporaryDirectory()
        self.ruta_json = Path(self.temp_dir.name) / "productos.json"
        self.repository = ProductoRepository(self.ruta_json)

    def tearDown(self) -> None:
        self.temp_dir.cleanup()

    def test_crear_producto_persiste_en_json(self) -> None:
        producto = self.repository.crear("Monitor", 900.0, 3)

        datos = json.loads(self.ruta_json.read_text(encoding="utf-8"))
        self.assertEqual(producto.id, 1)
        self.assertEqual(datos[0]["nombre"], "Monitor")

    def test_listar_productos_retorna_todos_los_registros(self) -> None:
        self.repository.crear("Monitor", 900.0, 3)
        self.repository.crear("Mouse", 50.0, 8)

        productos = self.repository.obtener_todos()

        self.assertEqual(len(productos), 2)
        self.assertEqual([producto.nombre for producto in productos], ["Monitor", "Mouse"])

    def test_buscar_producto_existente_por_id(self) -> None:
        producto_creado = self.repository.crear("Camara", 200.0, 2)

        producto = self.repository.obtener_por_id(producto_creado.id)

        self.assertIsNotNone(producto)
        self.assertEqual(producto.nombre, "Camara")

    def test_buscar_producto_inexistente_retorna_none(self) -> None:
        producto = self.repository.obtener_por_id(99)

        self.assertIsNone(producto)

    def test_actualizar_producto_existente(self) -> None:
        producto_creado = self.repository.crear("Tablet", 500.0, 2)

        producto = self.repository.actualizar(
            producto_creado.id,
            nombre="Tablet Pro",
            precio=650.0,
            stock=5,
        )

        self.assertIsNotNone(producto)
        self.assertEqual(producto.nombre, "Tablet Pro")
        self.assertEqual(producto.precio, 650.0)
        self.assertEqual(producto.stock, 5)

    def test_actualizar_producto_inexistente_retorna_none(self) -> None:
        producto = self.repository.actualizar(100, nombre="No existe")

        self.assertIsNone(producto)

    def test_eliminar_producto_existente(self) -> None:
        producto_creado = self.repository.crear("Impresora", 300.0, 1)

        eliminado = self.repository.eliminar(producto_creado.id)
        productos = self.repository.obtener_todos()

        self.assertTrue(eliminado)
        self.assertEqual(productos, [])

    def test_eliminar_producto_inexistente_retorna_false(self) -> None:
        eliminado = self.repository.eliminar(500)

        self.assertFalse(eliminado)

    def test_json_invalido_lanza_error_de_repositorio(self) -> None:
        self.ruta_json.write_text("{ json invalido", encoding="utf-8")

        with self.assertRaises(ProductoRepositoryError):
            self.repository.obtener_todos()


class ProductoControllerTest(unittest.TestCase):
    """Pruebas de la capa de controlador."""

    def setUp(self) -> None:
        self.temp_dir = tempfile.TemporaryDirectory()
        self.ruta_json = Path(self.temp_dir.name) / "productos.json"
        self.controller = ProductoController(ProductoRepository(self.ruta_json))

    def tearDown(self) -> None:
        self.temp_dir.cleanup()

    def test_controlador_crea_y_lista_productos(self) -> None:
        self.controller.crear_producto("Disco SSD", 250.0, 6)

        productos = self.controller.listar_productos()

        self.assertEqual(len(productos), 1)
        self.assertEqual(productos[0].nombre, "Disco SSD")

    def test_controlador_rechaza_id_invalido_al_buscar(self) -> None:
        with self.assertRaises(ValueError):
            self.controller.buscar_producto(0)

    def test_controlador_lanza_error_al_actualizar_inexistente(self) -> None:
        with self.assertRaises(ValueError):
            self.controller.actualizar_producto(999, nombre="Producto")

    def test_controlador_lanza_error_al_eliminar_inexistente(self) -> None:
        with self.assertRaises(ValueError):
            self.controller.eliminar_producto(999)


if __name__ == "__main__":
    unittest.main()

