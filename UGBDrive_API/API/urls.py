from django.urls import path,include
#from rest_framework.routers import DefaultRouter
#from .views import LoginViewSet, EntradaViewSet, SaidaViewSet, PendentesViewSet, HistoricoViewSet
from . import views

#router = DefaultRouter()
#router.register(r'login', LoginViewSet, basename='login')
#router.register(r'entrada', EntradaViewSet, basename='entrada')
#router.register(r'saida', SaidaViewSet, basename='saida')
#router.register(r'pendentes', PendentesViewSet, basename='pendentes')
#router.register(r'historico', HistoricoViewSet, basename='historico')
urlpatterns = [
 path('login/',views.FazerLogin),
 path('entrada/',views.CadastrarEntrada),
 path('saida/',views.CadastrarSaida),
 path('pendentes/',views.VerPendentes),
 path('historico/',views.VerHistorico),

 #path('', include(router.urls)),
]
