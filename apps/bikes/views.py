"""Vistas de la API para la gestión de motos."""

from rest_framework import viewsets, status
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response

from apps.bikes.exceptions import BikeNotCreatedException
from apps.bikes.models import Bike
from apps.bikes.serializer import BikeSerializer
from apps.bikes.services.bikes import create_user_bike


class MotorcycleViewSet(viewsets.ModelViewSet):
    """Endpoint CRUD de motos, disponible solo para usuarios autenticados."""

    queryset = Bike.objects.all()
    serializer_class = BikeSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Bike.objects.all().filter(id_fk_usuario=self.request.user)

    def create(self, request, *args, **kwargs):
        """Da de alta una moto para el usuario autenticado.

        Delegando la creación en ``create_user_bike``, responde 201 si se crea
        correctamente y 400 con el detalle del error si no es posible.

        Args:
            request: Petición con los datos de la moto en ``request.data``.
            *args: Argumentos posicionales heredados de ``ModelViewSet``.
            **kwargs: Argumentos nombrados heredados de ``ModelViewSet``.

        Returns:
            Response: 201 con un mensaje de éxito o 400 con el error.
        """
        try:
            user = request.user
            create_user_bike(user, self.request.data)
        except BikeNotCreatedException as ex:
            return Response(
                status=status.HTTP_400_BAD_REQUEST, data={"error": str(ex.default_detail)}
            )
        return Response(
            status=status.HTTP_201_CREATED, data={"msg": "Nueva montura creada correctamente"}
        )
