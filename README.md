# API JSONPlaceholder

Aplicación de consola en Python que consume https://jsonplaceholder.typicode.com
con operaciones CRUD (GET, GET por ID, POST, PUT, DELETE).

## Ejecutar

    python -m pip install requests prettytable
    python main.py

## Estructura

- `auxiliares/`: URLs, textos de menú, cliente HTTP y validaciones.
- `negocio/`: solicitudes HTTP de cada recurso.
- `presentación/`: menús, entradas del usuario y tablas de resultados.
- `main.py`: inicio de la aplicación.

## Recursos implementados

posts, comments, albums, photos, todos, users.

> JSONPlaceholder simula POST, PUT y DELETE: los cambios no se guardan.
