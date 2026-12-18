"""Capa de presentación: interacción con el usuario para albums."""
from auxiliares.ayudas import (
    pedir_entero,
    pedir_texto,
    informar_error,
    mostrar_en_paginas,
)
from negocio import negocio_albums as negocio

ID_MAXIMO = 100
COLUMNAS = ['id', 'userId', 'title']


def _fila(registro):
    return [registro.get("id"), registro.get("userId"), registro.get("title")]


def pedir_datos():
    """Solicita los campos de un album y los devuelve como diccionario."""
    return {
        "userId": pedir_entero("userId: "),
        "title": pedir_texto("Título: "),
    }


def _pedir_id():
    return pedir_entero(f"ID del album (1-{ID_MAXIMO}): ", 1, ID_MAXIMO)


def mostrar_todos():
    resultado = negocio.obtener_albums()
    if not resultado["ok"]:
        informar_error(resultado)
        return
    mostrar_en_paginas(resultado["datos"], COLUMNAS, _fila)


def mostrar_uno():
    id_album = _pedir_id()
    resultado = negocio.obtener_album(id_album)
    if not resultado["ok"]:
        informar_error(resultado)
        return
    mostrar_en_paginas([resultado["datos"]], COLUMNAS, _fila)


def crear():
    datos = pedir_datos()
    resultado = negocio.crear_album(datos)
    if not resultado["ok"]:
        informar_error(resultado)
        return
    print(f"✔ Solicitud exitosa (HTTP {resultado['codigo']}). Respuesta de la API:")
    mostrar_en_paginas([resultado["datos"]], COLUMNAS, _fila)
    print("Nota: la API es de prueba, el registro no se guarda realmente.")


def actualizar():
    id_album = _pedir_id()
    datos = pedir_datos()
    resultado = negocio.actualizar_album(id_album, datos)
    if not resultado["ok"]:
        informar_error(resultado)
        return
    print(f"✔ Solicitud exitosa (HTTP {resultado['codigo']}). Respuesta de la API:")
    mostrar_en_paginas([resultado["datos"]], COLUMNAS, _fila)
    print("Nota: la API es de prueba, el cambio no se guarda realmente.")


def eliminar():
    id_album = _pedir_id()
    resultado = negocio.eliminar_album(id_album)
    if not resultado["ok"]:
        informar_error(resultado)
        return
    print(f"✔ album {id_album} eliminado (HTTP {resultado['codigo']}). La API es de prueba.")
