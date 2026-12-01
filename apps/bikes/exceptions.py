"""Excepciones de la API relacionadas con la gestión de motos.

Define la excepción base para errores de consulta y creación de motos y una
especialización para los fallos al dar de alta una nueva moto.
"""

from rest_framework import status
from rest_framework.exceptions import APIException


class BikeException(APIException):
    """Error genérico al consultar o crear motos."""

    status_code = status.HTTP_500_INTERNAL_SERVER_ERROR
    default_detail = "Error en consulta/creacion de motos"
    default_code = "invalid_bike"


class BikeNotCreatedException(BikeException):
    """Error al dar de alta una nueva moto."""

    status_code = status.HTTP_400_BAD_REQUEST
    default_detail = (
        "No se ha podido de dar de alta la nueva montura, inténtelo de nuevo mas tarde."
    )
    default_code = "not_created"
