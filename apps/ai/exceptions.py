"""Excepciones de la API relacionadas con la generación de rutas con IA.

Cubre los fallos del servicio de Ollama, el guardado de la ruta generada y la
comunicación con el motor de rutas Valhalla.
"""

from rest_framework import status
from rest_framework.exceptions import APIException


class OllamaServiceException(APIException):
    """Error al invocar al servicio de Ollama para generar una ruta.

    Se responde con un estado 502 y el código ``ollama_service_error``.
    """

    status_code = status.HTTP_502_BAD_GATEWAY
    default_detail = "No se pudo generar la ruta con IA."
    default_code = "ollama_service_error"


class OllamaResponseException(OllamaServiceException):
    """Error cuando Ollama devuelve una respuesta no válida.

    Hereda de :class:`OllamaServiceException` y usa el código
    ``ollama_response_error``.
    """

    default_detail = "La respuesta de Ollama no es válida."
    default_code = "ollama_response_error"


class RoutePersistenceException(APIException):
    """Error al persistir la ruta generada.

    Se responde con un estado 500 y el código ``route_persistence_error``.
    """

    status_code = status.HTTP_500_INTERNAL_SERVER_ERROR
    default_detail = "No se pudo guardar la ruta generada."
    default_code = "route_persistence_error"


class RouteEngineServerNotFoundException(APIException):
    """Error cuando el servidor de Valhalla no está disponible.

    Se responde con un estado 500 y el código ``route_engine_server_error``.
    """

    status_code = status.HTTP_500_INTERNAL_SERVER_ERROR
    default_detail = "El servidor de Valhalla no esta disponible."
    default_code = "route_engine_server_error"
