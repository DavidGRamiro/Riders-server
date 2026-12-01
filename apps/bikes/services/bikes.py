"""Servicios para crear motos asociadas a un usuario."""

from django.db import IntegrityError

from apps.bikes.exceptions import BikeNotCreatedException
from apps.bikes.models import Bike
from apps.users.models import User


def create_user_bike(user: User, data):
    """Crea una moto nueva y la asocia al usuario indicado.

    Args:
        user: Usuario propietario de la moto.
        data: Datos de la moto a crear, usados como argumentos de
            ``Bike.objects.create``.

    Raises:
        BikeNotCreatedException: Si los datos no son válidos o se produce
            una violación de integridad al guardar la moto.
    """
    try:
        Bike.objects.create(id_fk_usuario=user, **data)
    except ValueError, IntegrityError:
        raise BikeNotCreatedException
