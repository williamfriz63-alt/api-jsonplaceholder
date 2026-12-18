"""Capa de negocio: solicitudes HTTP del recurso posts."""
from auxiliares.cliente import solicitar
from auxiliares.urls import URL_POSTS


def obtener_posts():
    """GET: consulta todos los posts."""
    return solicitar("GET", URL_POSTS)


def obtener_post(id_post):
    """GET por ID: consulta un post."""
    return solicitar("GET", f"{URL_POSTS}/{id_post}")


def crear_post(datos):
    """POST: crea un post (simulado por la API)."""
    return solicitar("POST", URL_POSTS, datos)


def actualizar_post(id_post, datos):
    """PUT: actualiza un post (simulado por la API)."""
    return solicitar("PUT", f"{URL_POSTS}/{id_post}", datos)


def eliminar_post(id_post):
    """DELETE: elimina un post (simulado por la API)."""
    return solicitar("DELETE", f"{URL_POSTS}/{id_post}")
