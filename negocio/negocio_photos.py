"""Capa de negocio: solicitudes HTTP del recurso photos."""
from auxiliares.cliente import solicitar
from auxiliares.urls import URL_PHOTOS


def obtener_photos():
    """GET: consulta todos los photos."""
    return solicitar("GET", URL_PHOTOS)


def obtener_photo(id_photo):
    """GET por ID: consulta un photo."""
    return solicitar("GET", f"{URL_PHOTOS}/{id_photo}")


def crear_photo(datos):
    """POST: crea un photo (simulado por la API)."""
    return solicitar("POST", URL_PHOTOS, datos)


def actualizar_photo(id_photo, datos):
    """PUT: actualiza un photo (simulado por la API)."""
    return solicitar("PUT", f"{URL_PHOTOS}/{id_photo}", datos)


def eliminar_photo(id_photo):
    """DELETE: elimina un photo (simulado por la API)."""
    return solicitar("DELETE", f"{URL_PHOTOS}/{id_photo}")
