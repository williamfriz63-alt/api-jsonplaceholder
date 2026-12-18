"""Capa de negocio: solicitudes HTTP del recurso albums."""
from auxiliares.cliente import solicitar
from auxiliares.urls import URL_ALBUMS


def obtener_albums():
    """GET: consulta todos los albums."""
    return solicitar("GET", URL_ALBUMS)


def obtener_album(id_album):
    """GET por ID: consulta un album."""
    return solicitar("GET", f"{URL_ALBUMS}/{id_album}")


def crear_album(datos):
    """POST: crea un album (simulado por la API)."""
    return solicitar("POST", URL_ALBUMS, datos)


def actualizar_album(id_album, datos):
    """PUT: actualiza un album (simulado por la API)."""
    return solicitar("PUT", f"{URL_ALBUMS}/{id_album}", datos)


def eliminar_album(id_album):
    """DELETE: elimina un album (simulado por la API)."""
    return solicitar("DELETE", f"{URL_ALBUMS}/{id_album}")
