"""Textos de los menús de la aplicación."""

MENU_PRINCIPAL = """
===== API JSONPlaceholder =====
1. Posts
2. Comments
3. Albums
4. Photos
5. Todos
6. Users
0. Salir
"""


def menu_recurso(titulo, singular, plural):
    """Devuelve el texto del submenú CRUD de un recurso."""
    return f"""
----- {titulo.upper()} -----
1. Consultar todos los {plural}.
2. Consultar {singular} por ID.
3. Crear {singular}.
4. Actualizar {singular}.
5. Eliminar {singular}.
6. Regresar al menú principal.
"""
