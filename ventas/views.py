from rest_framework import viewsets, permissions, filters
from django_filters.rest_framework import DjangoFilterBackend
from .models import (
    EstadoVenta, OrigenVenta, Venta, MetodoPago, PagoVenta,
    TipoEntrega, Categoria, EstadoProducto, Producto, DetalleVenta,
    Factura, Receta
)
from .serializers import (
    EstadoVentaSerializer, OrigenVentaSerializer, VentaSerializer, 
    MetodoPagoSerializer, PagoVentaSerializer, TipoEntregaSerializer,
    CategoriaSerializer, EstadoProductoSerializer, ProductoSerializer,
    DetalleVentaSerializer, FacturaSerializer, RecetaSerializer
)


class EstadoVentaViewSet(viewsets.ModelViewSet):
    queryset = EstadoVenta.objects.all()
    serializer_class = EstadoVentaSerializer
    permission_classes = [permissions.IsAuthenticated]


class OrigenVentaViewSet(viewsets.ModelViewSet):
    queryset = OrigenVenta.objects.all()
    serializer_class = OrigenVentaSerializer
    permission_classes = [permissions.IsAuthenticated]


class MetodoPagoViewSet(viewsets.ModelViewSet):
    queryset = MetodoPago.objects.all()
    serializer_class = MetodoPagoSerializer
    permission_classes = [permissions.IsAuthenticated]


class TipoEntregaViewSet(viewsets.ModelViewSet):
    queryset = TipoEntrega.objects.all()
    serializer_class = TipoEntregaSerializer
    permission_classes = [permissions.IsAuthenticated]


class CategoriaViewSet(viewsets.ModelViewSet):
    queryset = Categoria.objects.all()
    serializer_class = CategoriaSerializer
    permission_classes = [permissions.IsAuthenticated]
    filter_backends = [filters.SearchFilter]
    search_fields = ['nombreCategoria']


class EstadoProductoViewSet(viewsets.ModelViewSet):
    queryset = EstadoProducto.objects.all()
    serializer_class = EstadoProductoSerializer
    permission_classes = [permissions.IsAuthenticated]


class ProductoViewSet(viewsets.ModelViewSet):
    queryset = Producto.objects.all()
    serializer_class = ProductoSerializer
    permission_classes = [permissions.IsAuthenticated]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter]
    search_fields = ['nombre', 'descripcion']
    filterset_fields = ['idCategoria', 'idEstadoProducto']


class RecetaViewSet(viewsets.ModelViewSet):
    queryset = Receta.objects.all()
    serializer_class = RecetaSerializer
    permission_classes = [permissions.IsAuthenticated]
    filterset_fields = ['idProducto', 'idInsumo']


class VentaViewSet(viewsets.ModelViewSet):
    queryset = Venta.objects.all()
    serializer_class = VentaSerializer
    permission_classes = [permissions.IsAuthenticated]
    filter_backends = [DjangoFilterBackend, filters.OrderingFilter]
    filterset_fields = ['idCliente', 'idEstadoVenta']
    ordering = ['-fecha']


class PagoVentaViewSet(viewsets.ModelViewSet):
    queryset = PagoVenta.objects.all()
    serializer_class = PagoVentaSerializer
    permission_classes = [permissions.IsAuthenticated]
    filterset_fields = ['idVenta', 'idMetodoPago']


class DetalleVentaViewSet(viewsets.ModelViewSet):
    queryset = DetalleVenta.objects.all()
    serializer_class = DetalleVentaSerializer
    permission_classes = [permissions.IsAuthenticated]
    filterset_fields = ['idVenta', 'idProducto']


class FacturaViewSet(viewsets.ModelViewSet):
    queryset = Factura.objects.all()
    serializer_class = FacturaSerializer
    permission_classes = [permissions.IsAuthenticated]
    filter_backends = [filters.SearchFilter]
    search_fields = ['nroFactura', 'nit', 'razonSocial']

