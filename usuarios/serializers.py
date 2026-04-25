from rest_framework import serializers
from .models import EstadoUsuario, Usuario, Bitacora


class EstadoUsuarioSerializer(serializers.ModelSerializer):
    class Meta:
        model = EstadoUsuario
        fields = ['id', 'descripcion']


class UsuarioSerializer(serializers.ModelSerializer):
    idEstadoUsuario = EstadoUsuarioSerializer(read_only=True)
    idEstadoUsuario_id = serializers.IntegerField(write_only=True)
    
    class Meta:
        model = Usuario
        fields = [
            'id', 'nombreUsuario', 'correoElectronico', 'fechaCreacion',
            'idEstadoUsuario', 'idEstadoUsuario_id', 'es_activo', 
            'es_staff', 'es_superusuario'
        ]
        read_only_fields = ['fechaCreacion', 'id']
    
    def create(self, validated_data):
        validated_data.pop('idEstadoUsuario_id')
        return super().create(validated_data)


class BitacoraSerializer(serializers.ModelSerializer):
    idUsuario = UsuarioSerializer(read_only=True)
    idUsuario_id = serializers.IntegerField(write_only=True)
    
    class Meta:
        model = Bitacora
        fields = [
            'id', 'fechaLogueo', 'fechaLogout', 'ip', 
            'idUsuario', 'idUsuario_id'
        ]
        read_only_fields = ['fechaLogueo', 'fechaLogout', 'id']
