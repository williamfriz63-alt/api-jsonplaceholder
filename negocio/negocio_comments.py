"""Capa de negocio: solicitudes HTTP del recurso comments."""
from auxiliares.cliente import solicitar
from auxiliares.urls import URL_COMMENTS


def obtener_comments():
    """GET: consulta todos los comments."""
    return solicitar("GET", URL_COMMENTS)


def obtener_comment(id_comment):
    """GET por ID: consulta un comment."""
    return solicitar("GET", f"{URL_COMMENTS}/{id_comment}")


def crear_comment(datos):
    """POST: crea un comment (simulado por la API)."""
    return solicitar("POST", URL_COMMENTS, datos)


def actualizar_comment(id_comment, datos):
    """PUT: actualiza un comment (simulado por la API)."""
    return solicitar("PUT", f"{URL_COMMENTS}/{id_comment}", datos)


def eliminar_comment(id_comment):
    """DELETE: elimina un comment (simulado por la API)."""
    return solicitar("DELETE", f"{URL_COMMENTS}/{id_comment}")
