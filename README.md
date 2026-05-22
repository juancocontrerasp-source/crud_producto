# CRUD de Productos en Python

Proyecto academico de un CRUD profesional para la entidad `Producto`, construido
con Programacion Orientada a Objetos, arquitectura MVC, patron Repository/DAO,
persistencia en JSON y pruebas unitarias con `unittest`.

## Estructura

```text
crud_producto/
|-- app/
|   |-- models/
|   |   `-- producto.py
|   |-- controllers/
|   |   `-- producto_controller.py
|   |-- views/
|   |   `-- menu.py
|   |-- repositories/
|   |   `-- producto_repository.py
|   `-- data/
|       `-- productos.json
|-- tests/
|   `-- test_producto.py
|-- main.py
`-- README.md
```

## Requisitos

- Python 3.10 o superior.
- No requiere librerias externas.

## Ejecucion

Desde la carpeta `crud_producto`, ejecutar:

```bash
python main.py
```

El programa mostrara un menu de consola con estas opciones:

1. Crear producto
2. Listar productos
3. Actualizar producto
4. Eliminar producto
5. Salir

## Pruebas

Desde la carpeta `crud_producto`, ejecutar:

```bash
python -m unittest discover -s tests -v
```

El proyecto incluye mas de 10 pruebas unitarias que cubren:

- Creacion valida de productos.
- Validacion de nombre vacio.
- Validacion de precio negativo.
- Validacion de stock negativo.
- Conversion desde diccionarios incompletos.
- Persistencia real en JSON.
- Listado de productos.
- Busqueda por id existente e inexistente.
- Actualizacion existente e inexistente.
- Eliminacion existente e inexistente.
- Manejo de JSON invalido.
- Validaciones del controlador.

## Funcionamiento por capas

### Modelo: `Producto`

Archivo: `app/models/producto.py`

Representa la entidad principal del sistema. Contiene los atributos:

- `id`
- `nombre`
- `precio`
- `stock`

El modelo valida sus propios datos para evitar que existan productos invalidos.
Por ejemplo, el nombre no puede estar vacio, el precio no puede ser negativo y
el stock debe ser un entero no negativo.

### Repositorio/DAO: `ProductoRepository`

Archivo: `app/repositories/producto_repository.py`

Es la unica capa que conoce el archivo `productos.json`. Sus responsabilidades
son leer, escribir, crear, buscar, actualizar y eliminar productos en el archivo
JSON. Esta separacion aplica el principio de responsabilidad unica y facilita
cambiar la persistencia en el futuro.

### Controlador: `ProductoController`

Archivo: `app/controllers/producto_controller.py`

Coordina las operaciones entre la vista y el repositorio. Valida datos de
entrada como el `id` y transforma resultados del repositorio en respuestas
claras para la vista.

### Vista: `MenuProducto`

Archivo: `app/views/menu.py`

Contiene la interfaz de consola. Solicita datos al usuario y muestra mensajes,
pero no guarda informacion directamente ni contiene reglas de persistencia.

## Principios SOLID aplicados

- **S - Responsabilidad unica:** cada clase tiene una responsabilidad concreta.
  `Producto` modela datos, `ProductoRepository` persiste, `ProductoController`
  coordina y `MenuProducto` interactua con el usuario.
- **O - Abierto/cerrado:** se puede crear otro repositorio, por ejemplo para
  base de datos, sin cambiar la vista.
- **L - Sustitucion de Liskov:** el controlador depende de un objeto con el
  comportamiento esperado del repositorio.
- **I - Segregacion de interfaces:** las clases exponen metodos pequenos y
  enfocados.
- **D - Inversion de dependencias:** el controlador recibe el repositorio por
  constructor, lo que facilita pruebas y reemplazos.

## Validaciones y manejo de errores

El sistema valida:

- `id`: entero mayor que cero.
- `nombre`: texto no vacio y maximo 100 caracteres.
- `precio`: numero mayor o igual que cero.
- `stock`: entero mayor o igual que cero.
- JSON corrupto o con estructura incorrecta.
- Intentos de actualizar o eliminar productos inexistentes.

Los errores se comunican mediante `ValueError` para reglas de negocio y
`ProductoRepositoryError` para problemas de archivo o formato JSON.

## Ejemplo de almacenamiento JSON

```json
[
    {
        "id": 1,
        "nombre": "Teclado",
        "precio": 120.5,
        "stock": 10
    }
]
```

