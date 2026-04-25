from rest_framework import viewsets, permissions, filters
from django_filters.rest_framework import DjangoFilterBackend
from .models import EstadoUsuario, Usuario, Bitacora
from .serializers import EstadoUsuarioSerializer, UsuarioSerializer, BitacoraSerializer


class EstadoUsuarioViewSet(viewsets.ModelViewSet):
    """ViewSet para Estado de Usuario"""
    queryset = EstadoUsuario.objects.all()
    serializer_class = EstadoUsuarioSerializer
    permission_classes = [permissions.IsAuthenticated]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter]
    search_fields = ['descripcion']


class UsuarioViewSet(viewsets.ModelViewSet):
    """ViewSet para Usuario"""
    queryset = Usuario.objects.all()
    serializer_class = UsuarioSerializer
    permission_classes = [permissions.IsAuthenticated]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter]
    search_fields = ['nombreUsuario', 'correoElectronico']
    filterset_fields = ['es_activo', 'idEstadoUsuario']


class BitacoraViewSet(viewsets.ReadOnlyModelViewSet):
    """ViewSet de solo lectura para Bitacora"""
    queryset = Bitacora.objects.all()
    serializer_class = BitacoraSerializer
    permission_classes = [permissions.IsAuthenticated]
    filter_backends = [DjangoFilterBackend, filters.OrderingFilter]
    filterset_fields = ['idUsuario']
    ordering_fields = ['fechaLogueo']
    ordering = ['-fechaLogueo']

