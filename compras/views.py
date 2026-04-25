from rest_framework import viewsets, permissions, filters
from django_filters.rest_framework import DjangoFilterBackend
from .models import EstadoProveedor, Proveedor, EstadoCompra, Compra, DetalleCompra
from .serializers import (
    EstadoProveedorSerializer, ProveedorSerializer, EstadoCompraSerializer,
    CompraSerializer, DetalleCompraSerializer
)


class EstadoProveedorViewSet(viewsets.ModelViewSet):
    queryset = EstadoProveedor.objects.all()
    serializer_class = EstadoProveedorSerializer
    permission_classes = [permissions.IsAuthenticated]


class ProveedorViewSet(viewsets.ModelViewSet):
    queryset = Proveedor.objects.all()
    serializer_class = ProveedorSerializer
    permission_classes = [permissions.IsAuthenticated]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter]
    search_fields = ['razonSocial', 'nit', 'nombreContacto', 'correoElectronico']
    filterset_fields = ['idEstadoProveedor']


class EstadoCompraViewSet(viewsets.ModelViewSet):
    queryset = EstadoCompra.objects.all()
    serializer_class = EstadoCompraSerializer
    permission_classes = [permissions.IsAuthenticated]


class CompraViewSet(viewsets.ModelViewSet):
    queryset = Compra.objects.all()
    serializer_class = CompraSerializer
    permission_classes = [permissions.IsAuthenticated]
    filter_backends = [DjangoFilterBackend, filters.OrderingFilter]
    filterset_fields = ['idProveedor', 'idEstadoCompra']
    ordering = ['-fechaCompra']


class DetalleCompraViewSet(viewsets.ModelViewSet):
    queryset = DetalleCompra.objects.all()
    serializer_class = DetalleCompraSerializer
    permission_classes = [permissions.IsAuthenticated]
    filterset_fields = ['idCompra', 'idInsumo']

