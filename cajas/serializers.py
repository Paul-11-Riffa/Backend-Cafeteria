from rest_framework import serializers
from .models import EstadoCaja, Caja, SesionCaja
from usuarios.serializers import UsuarioSerializer


class EstadoCajaSerializer(serializers.ModelSerializer):
    class Meta:
        model = EstadoCaja
        fields = ['id', 'descripcion']


class CajaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Caja
        fields = ['id', 'nombre']


class SesionCajaSerializer(serializers.ModelSerializer):
    idUsuario = UsuarioSerializer(read_only=True)
    idCaja = CajaSerializer(read_only=True)
    idEstadoCaja = EstadoCajaSerializer(read_only=True)
    
    class Meta:
        model = SesionCaja
        fields = [
            'id', 'fechaApertura', 'fechaCierre', 'montoApertura',
            'montoAperturaSistema', 'montoCierre', 'montoCierreSistema',
            'idUsuario', 'idCaja', 'idEstadoCaja'
        ]
        read_only_fields = ['fechaApertura', 'id']
