"""Capa de presentación: interacción con el usuario para posts."""
from auxiliares.ayudas import (
    pedir_entero,
    pedir_texto,
    informar_error,
    mostrar_en_paginas,
)
from negocio import negocio_posts as negocio

ID_MAXIMO = 100
COLUMNAS = ['id', 'userId', 'title', 'body']


def _fila(registro):
    return [registro.get("id"), registro.get("userId"), registro.get("title"), registro.get("body")]


def pedir_datos():
    """Solicita los campos de un post y los devuelve como diccionario."""
    return {
        "userId": pedir_entero("userId: "),
        "title": pedir_texto("Título: "),
        "body": pedir_texto("Contenido: "),
    }


def _pedir_id():
    return pedir_entero(f"ID del post (1-{ID_MAXIMO}): ", 1, ID_MAXIMO)


def mostrar_todos():
    resultado = negocio.obtener_posts()
    if not resultado["ok"]:
        informar_error(resultado)
        return
    mostrar_en_paginas(resultado["datos"], COLUMNAS, _fila)


def mostrar_uno():
    id_post = _pedir_id()
    resultado = negocio.obtener_post(id_post)
    if not resultado["ok"]:
        informar_error(resultado)
        return
    mostrar_en_paginas([resultado["datos"]], COLUMNAS, _fila)


def crear():
    datos = pedir_datos()
    resultado = negocio.crear_post(datos)
    if not resultado["ok"]:
        informar_error(resultado)
        return
    print(f"✔ Solicitud exitosa (HTTP {resultado['codigo']}). Respuesta de la API:")
    mostrar_en_paginas([resultado["datos"]], COLUMNAS, _fila)
    print("Nota: la API es de prueba, el registro no se guarda realmente.")


def actualizar():
    id_post = _pedir_id()
    datos = pedir_datos()
    resultado = negocio.actualizar_post(id_post, datos)
    if not resultado["ok"]:
        informar_error(resultado)
        return
    print(f"✔ Solicitud exitosa (HTTP {resultado['codigo']}). Respuesta de la API:")
    mostrar_en_paginas([resultado["datos"]], COLUMNAS, _fila)
    print("Nota: la API es de prueba, el cambio no se guarda realmente.")


def eliminar():
    id_post = _pedir_id()
    resultado = negocio.eliminar_post(id_post)
    if not resultado["ok"]:
        informar_error(resultado)
        return
    print(f"✔ post {id_post} eliminado (HTTP {resultado['codigo']}). La API es de prueba.")
