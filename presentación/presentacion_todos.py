"""Capa de presentación: interacción con el usuario para todos."""
from auxiliares.ayudas import (
    pedir_booleano,
    pedir_entero,
    pedir_texto,
    informar_error,
    mostrar_en_paginas,
)
from negocio import negocio_todos as negocio

ID_MAXIMO = 200
COLUMNAS = ['id', 'userId', 'title', 'completed']


def _fila(registro):
    return [registro.get("id"), registro.get("userId"), registro.get("title"), registro.get("completed")]


def pedir_datos():
    """Solicita los campos de un todo y los devuelve como diccionario."""
    return {
        "userId": pedir_entero("userId: "),
        "title": pedir_texto("Título: "),
        "completed": pedir_booleano("¿Completada?"),
    }


def _pedir_id():
    return pedir_entero(f"ID del todo (1-{ID_MAXIMO}): ", 1, ID_MAXIMO)


def mostrar_todos():
    resultado = negocio.obtener_todos()
    if not resultado["ok"]:
        informar_error(resultado)
        return
    mostrar_en_paginas(resultado["datos"], COLUMNAS, _fila)


def mostrar_uno():
    id_todo = _pedir_id()
    resultado = negocio.obtener_todo(id_todo)
    if not resultado["ok"]:
        informar_error(resultado)
        return
    mostrar_en_paginas([resultado["datos"]], COLUMNAS, _fila)


def crear():
    datos = pedir_datos()
    resultado = negocio.crear_todo(datos)
    if not resultado["ok"]:
        informar_error(resultado)
        return
    print(f"✔ Solicitud exitosa (HTTP {resultado['codigo']}). Respuesta de la API:")
    mostrar_en_paginas([resultado["datos"]], COLUMNAS, _fila)
    print("Nota: la API es de prueba, el registro no se guarda realmente.")


def actualizar():
    id_todo = _pedir_id()
    datos = pedir_datos()
    resultado = negocio.actualizar_todo(id_todo, datos)
    if not resultado["ok"]:
        informar_error(resultado)
        return
    print(f"✔ Solicitud exitosa (HTTP {resultado['codigo']}). Respuesta de la API:")
    mostrar_en_paginas([resultado["datos"]], COLUMNAS, _fila)
    print("Nota: la API es de prueba, el cambio no se guarda realmente.")


def eliminar():
    id_todo = _pedir_id()
    resultado = negocio.eliminar_todo(id_todo)
    if not resultado["ok"]:
        informar_error(resultado)
        return
    print(f"✔ todo {id_todo} eliminado (HTTP {resultado['codigo']}). La API es de prueba.")
