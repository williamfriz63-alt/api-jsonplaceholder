"""Menú principal y submenús de cada recurso."""
from auxiliares.menus import MENU_PRINCIPAL, menu_recurso
from . import (
    presentacion_posts,
    presentacion_comments,
    presentacion_albums,
    presentacion_photos,
    presentacion_todos,
    presentacion_users,
)


def _submenu(titulo, singular, plural, modulo):
    """Submenú CRUD genérico: se repite hasta elegir la opción 6."""
    acciones = {
        "1": modulo.mostrar_todos,
        "2": modulo.mostrar_uno,
        "3": modulo.crear,
        "4": modulo.actualizar,
        "5": modulo.eliminar,
    }
    while True:
        print(menu_recurso(titulo, singular, plural))
        opcion = input("Opción: ").strip()
        if opcion == "6":
            return
        if opcion in acciones:
            acciones[opcion]()
        else:
            print("  ✗ Opción inválida. Elija un número del 1 al 6.")


def menu_posts():
    _submenu("Posts", "post", "posts", presentacion_posts)


def menu_comments():
    _submenu("Comments", "comment", "comments", presentacion_comments)


def menu_albums():
    _submenu("Albums", "album", "albums", presentacion_albums)


def menu_photos():
    _submenu("Photos", "photo", "photos", presentacion_photos)


def menu_todos():
    _submenu("Todos", "todo", "todos", presentacion_todos)


def menu_users():
    _submenu("Users", "user", "users", presentacion_users)


def menu_principal():
    submenus = {
        "1": menu_posts,
        "2": menu_comments,
        "3": menu_albums,
        "4": menu_photos,
        "5": menu_todos,
        "6": menu_users,
    }
    while True:
        print(MENU_PRINCIPAL)
        opcion = input("Opción: ").strip()
        if opcion == "0":
            print("¡Hasta luego!")
            return
        if opcion in submenus:
            submenus[opcion]()
        else:
            print("  ✗ Opción inválida. Elija un número del 0 al 6.")
