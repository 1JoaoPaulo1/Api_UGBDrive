from django.urls import path,include
from rest_framework.routers import DefaultRouter
from .views import LoginViewSet, EntradaViewSet, SaidaViewSet, PendentesViewSet, HistoricoViewSet


router = DefaultRouter()
router.register(r'login', LoginViewSet, basename='login')
router.register(r'entrada', EntradaViewSet, basename='entrada')
router.register(r'saida', SaidaViewSet, basename='saida')
router.register(r'pendentes', PendentesViewSet, basename='pendentes')
router.register(r'historico', HistoricoViewSet, basename='historico')


urlpatterns = [
 path('', include(router.urls)),
]
