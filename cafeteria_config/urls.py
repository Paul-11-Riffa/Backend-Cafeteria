"""
URL configuration for cafeteria_config project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
"""
from django.contrib import admin
from django.urls import path, include
from rest_framework.routers import DefaultRouter

# Importar todos los ViewSets
from usuarios.views import (
    EstadoUsuarioViewSet,
    UsuarioViewSet,
    BitacoraViewSet,
    RegisterView,
    LoginView,
    LogoutView,
)
from empleados.views import (
    TipoContratoViewSet, TurnoViewSet, EstadoCivilViewSet,
    NacionalidadViewSet, RolViewSet, EmpleadoViewSet
)
from clientes.views import ClienteViewSet
from cajas.views import EstadoCajaViewSet, CajaViewSet, SesionCajaViewSet
from compras.views import (
    EstadoProveedorViewSet, ProveedorViewSet, EstadoCompraViewSet,
    CompraViewSet, DetalleCompraViewSet
)
from inventario.views import (
    UnidadMedidaViewSet, InsumoViewSet, TipoMovimientoViewSet, InventarioViewSet
)
from ventas.views import (
    EstadoVentaViewSet, OrigenVentaViewSet, VentaViewSet, MetodoPagoViewSet,
    PagoVentaViewSet, TipoEntregaViewSet, CategoriaViewSet, EstadoProductoViewSet,
    ProductoViewSet, RecetaViewSet, DetalleVentaViewSet, FacturaViewSet
)

# Crear router
router = DefaultRouter()

# Registrar ViewSets de Usuarios
router.register(r'estado-usuario', EstadoUsuarioViewSet, basename='estado-usuario')
router.register(r'usuario', UsuarioViewSet, basename='usuario')
router.register(r'bitacora', BitacoraViewSet, basename='bitacora')

# Registrar ViewSets de Empleados
router.register(r'tipo-contrato', TipoContratoViewSet, basename='tipo-contrato')
router.register(r'turno', TurnoViewSet, basename='turno')
router.register(r'estado-civil', EstadoCivilViewSet, basename='estado-civil')
router.register(r'nacionalidad', NacionalidadViewSet, basename='nacionalidad')
router.register(r'rol', RolViewSet, basename='rol')
router.register(r'empleado', EmpleadoViewSet, basename='empleado')

# Registrar ViewSets de Clientes
router.register(r'cliente', ClienteViewSet, basename='cliente')

# Registrar ViewSets de Cajas
router.register(r'estado-caja', EstadoCajaViewSet, basename='estado-caja')
router.register(r'caja', CajaViewSet, basename='caja')
router.register(r'sesion-caja', SesionCajaViewSet, basename='sesion-caja')

# Registrar ViewSets de Compras
router.register(r'estado-proveedor', EstadoProveedorViewSet, basename='estado-proveedor')
router.register(r'proveedor', ProveedorViewSet, basename='proveedor')
router.register(r'estado-compra', EstadoCompraViewSet, basename='estado-compra')
router.register(r'compra', CompraViewSet, basename='compra')
router.register(r'detalle-compra', DetalleCompraViewSet, basename='detalle-compra')

# Registrar ViewSets de Inventario
router.register(r'unidad-medida', UnidadMedidaViewSet, basename='unidad-medida')
router.register(r'insumo', InsumoViewSet, basename='insumo')
router.register(r'tipo-movimiento', TipoMovimientoViewSet, basename='tipo-movimiento')
router.register(r'inventario', InventarioViewSet, basename='inventario')

# Registrar ViewSets de Ventas
router.register(r'estado-venta', EstadoVentaViewSet, basename='estado-venta')
router.register(r'origen-venta', OrigenVentaViewSet, basename='origen-venta')
router.register(r'venta', VentaViewSet, basename='venta')
router.register(r'metodo-pago', MetodoPagoViewSet, basename='metodo-pago')
router.register(r'pago-venta', PagoVentaViewSet, basename='pago-venta')
router.register(r'tipo-entrega', TipoEntregaViewSet, basename='tipo-entrega')
router.register(r'categoria', CategoriaViewSet, basename='categoria')
router.register(r'estado-producto', EstadoProductoViewSet, basename='estado-producto')
router.register(r'producto', ProductoViewSet, basename='producto')
router.register(r'receta', RecetaViewSet, basename='receta')
router.register(r'detalle-venta', DetalleVentaViewSet, basename='detalle-venta')
router.register(r'factura', FacturaViewSet, basename='factura')

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/auth/register/', RegisterView.as_view(), name='register'),
    path('api/auth/login/', LoginView.as_view(), name='login'),
    path('api/auth/logout/', LogoutView.as_view(), name='logout'),
    path('api/', include(router.urls)),
    path('api-auth/', include('rest_framework.urls')),
]
