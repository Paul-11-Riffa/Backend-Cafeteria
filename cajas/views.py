from rest_framework import viewsets, permissions, filters
from django_filters.rest_framework import DjangoFilterBackend
from .models import EstadoCaja, Caja, SesionCaja
from .serializers import EstadoCajaSerializer, CajaSerializer, SesionCajaSerializer


class EstadoCajaViewSet(viewsets.ModelViewSet):
    queryset = EstadoCaja.objects.all()
    serializer_class = EstadoCajaSerializer
    permission_classes = [permissions.IsAuthenticated]


class CajaViewSet(viewsets.ModelViewSet):
    queryset = Caja.objects.all()
    serializer_class = CajaSerializer
    permission_classes = [permissions.IsAuthenticated]
    filter_backends = [filters.SearchFilter]
    search_fields = ['nombre']


class SesionCajaViewSet(viewsets.ModelViewSet):
    queryset = SesionCaja.objects.all()
    serializer_class = SesionCajaSerializer
    permission_classes = [permissions.IsAuthenticated]
    filter_backends = [DjangoFilterBackend, filters.OrderingFilter]
    filterset_fields = ['idCaja', 'idEstadoCaja']
    ordering = ['-fechaApertura']

