from django.shortcuts import render
from rest_framework import viewsets
from .models import Login,Entrada,Saida,Pendentes,Historico
from .serializers import LoginSerializer,EntradaSerializer,SaidaSerializer,PendentesSerializer,HistoricoSerializer

# Create your views here.

class LoginViewSet(viewsets.ModelViewSet):
 queryset = Login.objects.all()
 serializer_class = LoginSerializer


class EntradaViewSet(viewsets.ModelViewSet):
 queryset = Entrada.objects.all()
 serializer_class = EntradaSerializer
    

class SaidaViewSet(viewsets.ModelViewSet):
 queryset = Saida.objects.all()
 serializer_class = SaidaSerializer


class PendentesViewSet(viewsets.ModelViewSet):
 queryset = Pendentes.objects.all()
 serializer_class = PendentesSerializer


class HistoricoViewSet(viewsets.ModelViewSet):
 queryset = Historico.objects.all()
 serializer_class = HistoricoSerializer
