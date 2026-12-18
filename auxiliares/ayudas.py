"""Funciones de ayuda: validación de entradas y presentación de tablas."""
from prettytable import PrettyTable


def pedir_texto(mensaje):
    """Pide un texto no vacío."""
    while True:
        texto = input(mensaje).strip()
        if texto:
            return texto
        print("  ✗ El campo no puede estar vacío.")


def pedir_entero(mensaje, minimo=1, maximo=None):
    """Pide un entero dentro de un rango, sin interrumpir la aplicación."""
    while True:
        texto = input(mensaje).strip()
        if not texto:
            print("  ✗ El campo no puede estar vacío.")
            continue
        try:
            numero = int(texto)
        except ValueError:
            print("  ✗ Debe ingresar un número entero.")
            continue
        if numero < minimo or (maximo is not None and numero > maximo):
            limite = f"entre {minimo} y {maximo}" if maximo is not None else f"mayor o igual a {minimo}"
            print(f"  ✗ El número debe estar {limite}.")
            continue
        return numero


def pedir_email(mensaje):
    """Pide un correo con formato básico válido."""
    while True:
        correo = pedir_texto(mensaje)
        usuario, _, dominio = correo.partition("@")
        if usuario and "." in dominio and " " not in correo:
            return correo
        print("  ✗ Ingrese un correo válido (ej: nombre@dominio.cl).")


def pedir_url(mensaje):
    """Pide una URL que comience con http:// o https://."""
    while True:
        url = pedir_texto(mensaje)
        if url.startswith(("http://", "https://")):
            return url
        print("  ✗ La URL debe comenzar con http:// o https://.")


def pedir_booleano(mensaje):
    """Pide s/n y devuelve True o False (booleano real, no texto)."""
    while True:
        texto = input(mensaje + " (s/n): ").strip().lower()
        if texto in ("s", "si", "sí", "true", "1"):
            return True
        if texto in ("n", "no", "false", "0"):
            return False
        print("  ✗ Responda 's' o 'n'.")


def informar_error(resultado):
    """Muestra el mensaje de error de una solicitud fallida."""
    print(f"  ✗ {resultado['error']}")


def mostrar_en_paginas(registros, columnas, fila, por_pagina=25):
    """Muestra registros en tablas, por páginas si son muchos."""
    total = len(registros)
    if total == 0:
        print("No hay registros para mostrar.")
        return
    for inicio in range(0, total, por_pagina):
        tabla = PrettyTable(columnas)
        tabla.align = "l"
        tabla.max_width = 35
        for registro in registros[inicio:inicio + por_pagina]:
            tabla.add_row(fila(registro))
        print(tabla)
        fin = min(inicio + por_pagina, total)
        if fin < total:
            respuesta = input(f"Mostrando {fin} de {total}. Enter = siguiente, q = salir: ")
            if respuesta.strip().lower() == "q":
                return
    if total > 1:
        print(f"Total de registros: {total}")
