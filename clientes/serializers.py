from rest_framework import serializers
from .models import Cliente
from usuarios.serializers import UsuarioSerializer


class ClienteSerializer(serializers.ModelSerializer):
    idUsuario = UsuarioSerializer(read_only=True)
    idUsuario_id = serializers.IntegerField(write_only=True)
    
    class Meta:
        model = Cliente
        fields = [
            'id', 'nombre', 'apellido', 'correoElectronico', 'celular',
            'telefono', 'fechaNacimiento', 'puntosAcumulados',
            'idUsuario', 'idUsuario_id'
        ]
        read_only_fields = ['id', 'puntosAcumulados']
