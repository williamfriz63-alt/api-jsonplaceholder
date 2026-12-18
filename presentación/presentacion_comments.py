"""Capa de presentación: interacción con el usuario para comments."""
from auxiliares.ayudas import (
    pedir_email,
    pedir_entero,
    pedir_texto,
    informar_error,
    mostrar_en_paginas,
)
from negocio import negocio_comments as negocio

ID_MAXIMO = 500
COLUMNAS = ['id', 'postId', 'name', 'email', 'body']


def _fila(registro):
    return [registro.get("id"), registro.get("postId"), registro.get("name"), registro.get("email"), registro.get("body")]


def pedir_datos():
    """Solicita los campos de un comment y los devuelve como diccionario."""
    return {
        "postId": pedir_entero("postId: "),
        "name": pedir_texto("Nombre: "),
        "email": pedir_email("Correo: "),
        "body": pedir_texto("Comentario: "),
    }


def _pedir_id():
    return pedir_entero(f"ID del comment (1-{ID_MAXIMO}): ", 1, ID_MAXIMO)


def mostrar_todos():
    resultado = negocio.obtener_comments()
    if not resultado["ok"]:
        informar_error(resultado)
        return
    mostrar_en_paginas(resultado["datos"], COLUMNAS, _fila)


def mostrar_uno():
    id_comment = _pedir_id()
    resultado = negocio.obtener_comment(id_comment)
    if not resultado["ok"]:
        informar_error(resultado)
        return
    mostrar_en_paginas([resultado["datos"]], COLUMNAS, _fila)


def crear():
    datos = pedir_datos()
    resultado = negocio.crear_comment(datos)
    if not resultado["ok"]:
        informar_error(resultado)
        return
    print(f"✔ Solicitud exitosa (HTTP {resultado['codigo']}). Respuesta de la API:")
    mostrar_en_paginas([resultado["datos"]], COLUMNAS, _fila)
    print("Nota: la API es de prueba, el registro no se guarda realmente.")


def actualizar():
    id_comment = _pedir_id()
    datos = pedir_datos()
    resultado = negocio.actualizar_comment(id_comment, datos)
    if not resultado["ok"]:
        informar_error(resultado)
        return
    print(f"✔ Solicitud exitosa (HTTP {resultado['codigo']}). Respuesta de la API:")
    mostrar_en_paginas([resultado["datos"]], COLUMNAS, _fila)
    print("Nota: la API es de prueba, el cambio no se guarda realmente.")


def eliminar():
    id_comment = _pedir_id()
    resultado = negocio.eliminar_comment(id_comment)
    if not resultado["ok"]:
        informar_error(resultado)
        return
    print(f"✔ comment {id_comment} eliminado (HTTP {resultado['codigo']}). La API es de prueba.")
