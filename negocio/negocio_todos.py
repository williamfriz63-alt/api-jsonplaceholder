"""Capa de negocio: solicitudes HTTP del recurso todos."""
from auxiliares.cliente import solicitar
from auxiliares.urls import URL_TODOS


def obtener_todos():
    """GET: consulta todos los todos."""
    return solicitar("GET", URL_TODOS)


def obtener_todo(id_todo):
    """GET por ID: consulta un todo."""
    return solicitar("GET", f"{URL_TODOS}/{id_todo}")


def crear_todo(datos):
    """POST: crea un todo (simulado por la API)."""
    return solicitar("POST", URL_TODOS, datos)


def actualizar_todo(id_todo, datos):
    """PUT: actualiza un todo (simulado por la API)."""
    return solicitar("PUT", f"{URL_TODOS}/{id_todo}", datos)


def eliminar_todo(id_todo):
    """DELETE: elimina un todo (simulado por la API)."""
    return solicitar("DELETE", f"{URL_TODOS}/{id_todo}")
