"""Cliente HTTP común para todos los módulos de negocio."""
import requests


def _resultado(ok, codigo=None, datos=None, error=None):
    return {"ok": ok, "codigo": codigo, "datos": datos, "error": error}


def solicitar(metodo, url, datos=None):
    """Envía una solicitud HTTP y devuelve un diccionario con:
    ok (bool), codigo (HTTP), datos (JSON de la respuesta) y error (mensaje).
    """
    try:
        respuesta = requests.request(metodo, url, json=datos, timeout=10)
    except requests.exceptions.ConnectionError:
        return _resultado(False, error="No se pudo conectar con el servidor. "
                                       "Revise su conexión a internet.")
    except requests.exceptions.Timeout:
        return _resultado(False, error="El servidor tardó demasiado en responder.")
    except requests.exceptions.RequestException as error:
        return _resultado(False, error=f"Error al realizar la solicitud: {error}")

    codigo = respuesta.status_code
    if 200 <= codigo < 300:
        try:
            contenido = respuesta.json()
        except ValueError:
            contenido = {}
        return _resultado(True, codigo, contenido)

    if codigo == 404:
        return _resultado(False, codigo, error="Error HTTP 404: el registro no existe.")
    return _resultado(False, codigo, error=f"Error HTTP {codigo}: la solicitud no fue exitosa.")
