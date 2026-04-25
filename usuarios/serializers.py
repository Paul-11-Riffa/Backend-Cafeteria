from rest_framework import serializers
from django.contrib.auth.models import User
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


class RegisterSerializer(serializers.Serializer):
    username = serializers.CharField(max_length=150)
    email = serializers.EmailField(required=False, allow_blank=True)
    password = serializers.CharField(write_only=True, min_length=8)
    password_confirm = serializers.CharField(write_only=True, min_length=8)

    def validate_username(self, value):
        if User.objects.filter(username=value).exists():
            raise serializers.ValidationError('Este nombre de usuario ya existe.')
        return value

    def validate(self, attrs):
        if attrs['password'] != attrs['password_confirm']:
            raise serializers.ValidationError({'password_confirm': 'Las contrasenas no coinciden.'})
        return attrs

    def create(self, validated_data):
        validated_data.pop('password_confirm')
        return User.objects.create_user(**validated_data)


class LoginSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField(write_only=True)
