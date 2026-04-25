from rest_framework import serializers
from .models import (
    EstadoVenta, OrigenVenta, Venta, MetodoPago, PagoVenta,
    TipoEntrega, Categoria, EstadoProducto, Producto, DetalleVenta,
    Factura, Receta
)
from usuarios.serializers import UsuarioSerializer
from clientes.serializers import ClienteSerializer
from inventario.serializers import InsumoSerializer


class EstadoVentaSerializer(serializers.ModelSerializer):
    class Meta:
        model = EstadoVenta
        fields = ['id', 'descripcion']


class OrigenVentaSerializer(serializers.ModelSerializer):
    class Meta:
        model = OrigenVenta
        fields = ['id', 'descripcion']


class MetodoPagoSerializer(serializers.ModelSerializer):
    class Meta:
        model = MetodoPago
        fields = ['id', 'descripcion']


class TipoEntregaSerializer(serializers.ModelSerializer):
    class Meta:
        model = TipoEntrega
        fields = ['id', 'descripcion']


class CategoriaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Categoria
        fields = ['id', 'nombreCategoria', 'estado', 'descripcion']


class EstadoProductoSerializer(serializers.ModelSerializer):
    class Meta:
        model = EstadoProducto
        fields = ['id', 'descripcion']


class ProductoSerializer(serializers.ModelSerializer):
    idCategoria = CategoriaSerializer(read_only=True)
    idEstadoProducto = EstadoProductoSerializer(read_only=True)
    
    class Meta:
        model = Producto
        fields = [
            'id', 'nombre', 'descripcion', 'costoUnitario',
            'idCategoria', 'idEstadoProducto'
        ]
        read_only_fields = ['id']


class RecetaSerializer(serializers.ModelSerializer):
    idProducto = ProductoSerializer(read_only=True)
    idInsumo = InsumoSerializer(read_only=True)
    
    class Meta:
        model = Receta
        fields = [
            'idProducto', 'idInsumo', 'cantidadNecesaria'
        ]


class DetalleVentaSerializer(serializers.ModelSerializer):
    idProducto = ProductoSerializer(read_only=True)
    idTipoEntrega = TipoEntregaSerializer(read_only=True)
    
    class Meta:
        model = DetalleVenta
        fields = [
            'id', 'cantidad', 'precioUnitario', 'subtotal',
            'idVenta', 'idProducto', 'idTipoEntrega'
        ]
        read_only_fields = ['subtotal', 'id']


class PagoVentaSerializer(serializers.ModelSerializer):
    idMetodoPago = MetodoPagoSerializer(read_only=True)
    
    class Meta:
        model = PagoVenta
        fields = [
            'idMetodoPago', 'idVenta', 'montoPagado', 'fechaPago'
        ]
        read_only_fields = ['fechaPago']


class VentaSerializer(serializers.ModelSerializer):
    idEstadoVenta = EstadoVentaSerializer(read_only=True)
    idCliente = ClienteSerializer(read_only=True)
    idUsuario = UsuarioSerializer(read_only=True)
    idOrigenVenta = OrigenVentaSerializer(read_only=True)
    detalles = DetalleVentaSerializer(source='detalleventa_set', read_only=True, many=True)
    pagos = PagoVentaSerializer(source='pagoventa_set', read_only=True, many=True)
    
    class Meta:
        model = Venta
        fields = [
            'id', 'fecha', 'subtotal', 'descuento', 'totalFinal',
            'idEstadoVenta', 'idCliente', 'idUsuario',
            'idSesionCaja', 'idOrigenVenta', 'detalles', 'pagos'
        ]
        read_only_fields = ['fecha', 'id']


class FacturaSerializer(serializers.ModelSerializer):
    idVenta = VentaSerializer(read_only=True)
    
    class Meta:
        model = Factura
        fields = ['id', 'nit', 'razonSocial', 'nroFactura', 'idVenta']
        read_only_fields = ['id']
