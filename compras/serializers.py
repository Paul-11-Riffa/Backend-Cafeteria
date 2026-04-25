from rest_framework import serializers
from .models import EstadoProveedor, Proveedor, EstadoCompra, Compra, DetalleCompra
from usuarios.serializers import UsuarioSerializer
from inventario.serializers import InsumoSerializer


class EstadoProveedorSerializer(serializers.ModelSerializer):
    class Meta:
        model = EstadoProveedor
        fields = ['id', 'descripcion']


class ProveedorSerializer(serializers.ModelSerializer):
    idEstadoProveedor = EstadoProveedorSerializer(read_only=True)
    
    class Meta:
        model = Proveedor
        fields = [
            'id', 'razonSocial', 'nit', 'nombreContacto', 'telefonocontacto',
            'correoElectronico', 'direccion', 'idEstadoProveedor'
        ]
        read_only_fields = ['id']


class EstadoCompraSerializer(serializers.ModelSerializer):
    class Meta:
        model = EstadoCompra
        fields = ['id', 'descripcion']


class DetalleCompraSerializer(serializers.ModelSerializer):
    idInsumo = InsumoSerializer(read_only=True)
    
    class Meta:
        model = DetalleCompra
        fields = [
            'idCompra', 'idInsumo', 'cantidad', 'precioUnitario', 'subtotal'
        ]
        read_only_fields = ['subtotal']


class CompraSerializer(serializers.ModelSerializer):
    idUsuario = UsuarioSerializer(read_only=True)
    idEstadoCompra = EstadoCompraSerializer(read_only=True)
    idProveedor = ProveedorSerializer(read_only=True)
    detalles = DetalleCompraSerializer(source='detallecompra_set', read_only=True, many=True)
    
    class Meta:
        model = Compra
        fields = [
            'id', 'nroFacturaProveedor', 'fechaCompra', 'totalCompra',
            'idUsuario', 'idEstadoCompra', 'idProveedor', 'detalles'
        ]
        read_only_fields = ['fechaCompra', 'id']
