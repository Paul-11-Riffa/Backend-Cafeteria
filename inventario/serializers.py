from rest_framework import serializers
from .models import UnidadMedida, Insumo, TipoMovimiento, Inventario
from usuarios.serializers import UsuarioSerializer


class UnidadMedidaSerializer(serializers.ModelSerializer):
    class Meta:
        model = UnidadMedida
        fields = ['id', 'descripcion']


class InsumoSerializer(serializers.ModelSerializer):
    idUnidadMedida = UnidadMedidaSerializer(read_only=True)
    
    class Meta:
        model = Insumo
        fields = [
            'id', 'nombre', 'stockActual', 'stockMinimo', 'idUnidadMedida'
        ]
        read_only_fields = ['id']


class TipoMovimientoSerializer(serializers.ModelSerializer):
    class Meta:
        model = TipoMovimiento
        fields = ['id', 'descripcion']


class InventarioSerializer(serializers.ModelSerializer):
    idUsuario = UsuarioSerializer(read_only=True)
    idInsumo = InsumoSerializer(read_only=True)
    
    class Meta:
        model = Inventario
        fields = [
            'id', 'cantidad', 'fechaMovimiento', 'idUsuario', 'idInsumo'
        ]
        read_only_fields = ['fechaMovimiento', 'id']
