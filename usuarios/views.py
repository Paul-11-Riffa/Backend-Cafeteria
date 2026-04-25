from rest_framework import viewsets, permissions, filters
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.authtoken.models import Token
from django.contrib.auth import authenticate, logout as django_logout
from django_filters.rest_framework import DjangoFilterBackend
from .models import EstadoUsuario, Usuario, Bitacora
from .serializers import (
    EstadoUsuarioSerializer,
    UsuarioSerializer,
    BitacoraSerializer,
    RegisterSerializer,
    LoginSerializer,
)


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


class RegisterView(APIView):
    permission_classes = [permissions.AllowAny]

    def post(self, request):
        serializer = RegisterSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.save()
        token, _ = Token.objects.get_or_create(user=user)

        return Response(
            {
                'message': 'Usuario registrado correctamente.',
                'token': token.key,
                'user': {
                    'id': user.id,
                    'username': user.username,
                    'email': user.email,
                },
            },
            status=status.HTTP_201_CREATED,
        )


class LoginView(APIView):
    permission_classes = [permissions.AllowAny]

    def post(self, request):
        serializer = LoginSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        user = authenticate(
            username=serializer.validated_data['username'],
            password=serializer.validated_data['password'],
        )

        if not user:
            return Response(
                {'detail': 'Credenciales invalidas.'},
                status=status.HTTP_400_BAD_REQUEST,
            )

        token, _ = Token.objects.get_or_create(user=user)
        return Response(
            {
                'message': 'Login exitoso.',
                'token': token.key,
                'user': {
                    'id': user.id,
                    'username': user.username,
                    'email': user.email,
                },
            },
            status=status.HTTP_200_OK,
        )


class LogoutView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request):
        Token.objects.filter(user=request.user).delete()
        django_logout(request)
        return Response({'message': 'Logout exitoso.'}, status=status.HTTP_200_OK)

