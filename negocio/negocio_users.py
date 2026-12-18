"""Capa de negocio: solicitudes HTTP del recurso users."""
from auxiliares.cliente import solicitar
from auxiliares.urls import URL_USERS


def obtener_users():
    """GET: consulta todos los users."""
    return solicitar("GET", URL_USERS)


def obtener_user(id_user):
    """GET por ID: consulta un user."""
    return solicitar("GET", f"{URL_USERS}/{id_user}")


def crear_user(datos):
    """POST: crea un user (simulado por la API)."""
    return solicitar("POST", URL_USERS, datos)


def actualizar_user(id_user, datos):
    """PUT: actualiza un user (simulado por la API)."""
    return solicitar("PUT", f"{URL_USERS}/{id_user}", datos)


def eliminar_user(id_user):
    """DELETE: elimina un user (simulado por la API)."""
    return solicitar("DELETE", f"{URL_USERS}/{id_user}")
