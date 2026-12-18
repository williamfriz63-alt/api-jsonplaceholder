"""Capa de presentación: interacción con el usuario para photos."""
from auxiliares.ayudas import (
    pedir_entero,
    pedir_texto,
    pedir_url,
    informar_error,
    mostrar_en_paginas,
)
from negocio import negocio_photos as negocio

ID_MAXIMO = 5000
COLUMNAS = ['id', 'albumId', 'title', 'url', 'thumbnailUrl']


def _fila(registro):
    return [registro.get("id"), registro.get("albumId"), registro.get("title"), registro.get("url"), registro.get("thumbnailUrl")]


def pedir_datos():
    """Solicita los campos de un photo y los devuelve como diccionario."""
    return {
        "albumId": pedir_entero("albumId: "),
        "title": pedir_texto("Título: "),
        "url": pedir_url("URL de la foto: "),
        "thumbnailUrl": pedir_url("URL de la miniatura: "),
    }


def _pedir_id():
    return pedir_entero(f"ID del photo (1-{ID_MAXIMO}): ", 1, ID_MAXIMO)


def mostrar_todos():
    resultado = negocio.obtener_photos()
    if not resultado["ok"]:
        informar_error(resultado)
        return
    mostrar_en_paginas(resultado["datos"], COLUMNAS, _fila)


def mostrar_uno():
    id_photo = _pedir_id()
    resultado = negocio.obtener_photo(id_photo)
    if not resultado["ok"]:
        informar_error(resultado)
        return
    mostrar_en_paginas([resultado["datos"]], COLUMNAS, _fila)


def crear():
    datos = pedir_datos()
    resultado = negocio.crear_photo(datos)
    if not resultado["ok"]:
        informar_error(resultado)
        return
    print(f"✔ Solicitud exitosa (HTTP {resultado['codigo']}). Respuesta de la API:")
    mostrar_en_paginas([resultado["datos"]], COLUMNAS, _fila)
    print("Nota: la API es de prueba, el registro no se guarda realmente.")


def actualizar():
    id_photo = _pedir_id()
    datos = pedir_datos()
    resultado = negocio.actualizar_photo(id_photo, datos)
    if not resultado["ok"]:
        informar_error(resultado)
        return
    print(f"✔ Solicitud exitosa (HTTP {resultado['codigo']}). Respuesta de la API:")
    mostrar_en_paginas([resultado["datos"]], COLUMNAS, _fila)
    print("Nota: la API es de prueba, el cambio no se guarda realmente.")


def eliminar():
    id_photo = _pedir_id()
    resultado = negocio.eliminar_photo(id_photo)
    if not resultado["ok"]:
        informar_error(resultado)
        return
    print(f"✔ photo {id_photo} eliminado (HTTP {resultado['codigo']}). La API es de prueba.")
