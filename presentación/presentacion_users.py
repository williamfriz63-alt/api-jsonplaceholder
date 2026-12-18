"""Capa de presentación: interacción con el usuario para users."""
from auxiliares.ayudas import (
    pedir_email,
    pedir_entero,
    pedir_texto,
    informar_error,
    mostrar_en_paginas,
)
from negocio import negocio_users as negocio

ID_MAXIMO = 10
COLUMNAS = ['id', 'name', 'username', 'email', 'phone', 'website', 'city', 'company']


def _fila(registro):
    return [
        registro.get("id"),
        registro.get("name"),
        registro.get("username"),
        registro.get("email"),
        registro.get("phone"),
        registro.get("website"),
        (registro.get("address") or {}).get("city"),
        (registro.get("company") or {}).get("name"),
    ]


def pedir_datos():
    """Solicita los campos de un user y los devuelve como diccionario."""
    return {
        "name": pedir_texto("Nombre: "),
        "username": pedir_texto("Nombre de usuario: "),
        "email": pedir_email("Correo: "),
        "phone": pedir_texto("Teléfono: "),
        "website": pedir_texto("Sitio web: "),
        "address": {
            "street": pedir_texto("Calle: "),
            "suite": pedir_texto("Departamento/Suite: "),
            "city": pedir_texto("Ciudad: "),
            "zipcode": pedir_texto("Código postal: "),
        },
        "company": {"name": pedir_texto("Empresa: ")},
    }


def _pedir_id():
    return pedir_entero(f"ID del user (1-{ID_MAXIMO}): ", 1, ID_MAXIMO)


def mostrar_todos():
    resultado = negocio.obtener_users()
    if not resultado["ok"]:
        informar_error(resultado)
        return
    mostrar_en_paginas(resultado["datos"], COLUMNAS, _fila)


def mostrar_uno():
    id_user = _pedir_id()
    resultado = negocio.obtener_user(id_user)
    if not resultado["ok"]:
        informar_error(resultado)
        return
    mostrar_en_paginas([resultado["datos"]], COLUMNAS, _fila)


def crear():
    datos = pedir_datos()
    resultado = negocio.crear_user(datos)
    if not resultado["ok"]:
        informar_error(resultado)
        return
    print(f"✔ Solicitud exitosa (HTTP {resultado['codigo']}). Respuesta de la API:")
    mostrar_en_paginas([resultado["datos"]], COLUMNAS, _fila)
    print("Nota: la API es de prueba, el registro no se guarda realmente.")


def actualizar():
    id_user = _pedir_id()
    datos = pedir_datos()
    resultado = negocio.actualizar_user(id_user, datos)
    if not resultado["ok"]:
        informar_error(resultado)
        return
    print(f"✔ Solicitud exitosa (HTTP {resultado['codigo']}). Respuesta de la API:")
    mostrar_en_paginas([resultado["datos"]], COLUMNAS, _fila)
    print("Nota: la API es de prueba, el cambio no se guarda realmente.")


def eliminar():
    id_user = _pedir_id()
    resultado = negocio.eliminar_user(id_user)
    if not resultado["ok"]:
        informar_error(resultado)
        return
    print(f"✔ user {id_user} eliminado (HTTP {resultado['codigo']}). La API es de prueba.")
