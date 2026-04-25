from rest_framework import serializers
from .models import (
    TipoContrato, Turno, EstadoCivil, Nacionalidad, Rol, Empleado
)


class TipoContratoSerializer(serializers.ModelSerializer):
    class Meta:
        model = TipoContrato
        fields = ['id', 'descripcion']


class TurnoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Turno
        fields = ['id', 'descripcion']


class EstadoCivilSerializer(serializers.ModelSerializer):
    class Meta:
        model = EstadoCivil
        fields = ['id', 'descripcion']


class NacionalidadSerializer(serializers.ModelSerializer):
    class Meta:
        model = Nacionalidad
        fields = ['id', 'descripcion']


class RolSerializer(serializers.ModelSerializer):
    class Meta:
        model = Rol
        fields = ['id', 'descripcion']


class EmpleadoSerializer(serializers.ModelSerializer):
    idTipoContrato = TipoContratoSerializer(read_only=True)
    idTurno = TurnoSerializer(read_only=True)
    idEstadoCivil = EstadoCivilSerializer(read_only=True)
    idNacionalidad = NacionalidadSerializer(read_only=True)
    idRol = RolSerializer(read_only=True)
    
    class Meta:
        model = Empleado
        fields = [
            'id', 'nombre', 'apellido', 'numeroCarnetIdentidad', 'celular',
            'telefono', 'telefonoContacto', 'nombreContacto', 'email',
            'direccion', 'salarioAcutal', 'idTipoContrato', 'idTurno',
            'idEstadoCivil', 'idNacionalidad', 'idRol'
        ]
        read_only_fields = ['id']
