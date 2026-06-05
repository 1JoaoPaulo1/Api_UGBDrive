import time
from django.shortcuts import render
#from rest_framework import viewsets
from rest_framework.response import Response
from rest_framework.decorators import api_view
from .models import Login,Entrada,Saida,Pendentes,Historico
from .serializers import LoginSerializer,EntradaSerializer,SaidaSerializer,PendentesSerializer,HistoricoSerializer

# Create your views here.

#class LoginViewSet(viewsets.ModelViewSet):
# queryset = Login.objects.all()
# serializer_class = LoginSerializer


#class EntradaViewSet(viewsets.ModelViewSet):
# queryset = Entrada.objects.all()
# serializer_class = EntradaSerializer
    

#class SaidaViewSet(viewsets.ModelViewSet):
# queryset = Saida.objects.all()
# serializer_class = SaidaSerializer


#class PendentesViewSet(viewsets.ModelViewSet):
# queryset = Pendentes.objects.all()
# serializer_class = PendentesSerializer


#class HistoricoViewSet(viewsets.ModelViewSet):
# queryset = Historico.objects.all()
# serializer_class = HistoricoSerializer
@api_view(['POST']) # Limita os métodos utilizáveis
def FazerLogin(request):
 serializer = LoginSerializer(data=request.data)#O campo data do serializer é igual aos dados passados no post.
 if serializer.is_valid():# Se o serializer for válido o valor retornado é true ( Essa parte é obrigatória )
  print("Formato válido")
  valor = serializer.data # Apesar de o tipo desse arquivo não ser um dicionário, é possível extrair valores dele como se fosse um
  registro = Login.objects.filter(email=valor['email'],senha=valor['senha'])#Busco por um usuário e senha no banco de dados
  if len(registro) == 1: # usuário e senha corretos
   return Response({'login':'valido'})
  else:#usuário ou senha incorretos
   return Response({'login':'invalido','erro':'usuário ou senha incorretos'})
   
 return Response({'login':'invalido','erro':'Dados Inválidos'})#Formato inválido significa login inválido
 
@api_view(['POST'])
def CadastrarEntrada(request):
 serializer = EntradaSerializer(data = request.data)#O campo data do serializer é igual aos dados passados no post.
 if serializer.is_valid():# Se o serializer for válido o valor retornado é true ( Essa parte é obrigatória )
  valor = serializer.data
  if len(valor['placa'])!= 7:#Placa com número de caractéres diferente de 7
   return Response({'cadastro':'invalido','erro':'Placa Inválida'})#Placa Inválida
  data_registrar = str(int(round(time.time(),0)))
  entrada = Entrada(placa=valor['placa'],data_entrada=data_registrar) # cria um objeto com os dados a serem inseridos
  teste = Pendentes.objects.filter(placa=valor['placa'])
  if len(teste) >= 1: # Já existe essa placa cadastrada
   return Response({'cadastro':'invalido','erro':'Consta que o carro já está estacionado'})#Consta que o carro já está no estacionamento, logo não pode entrar denovo
  
  else: # O carro ainda não estava estacionado e agora vai estacionar
   pendentes = Pendentes(placa = valor['placa'],data_entrada=data_registrar)
   pendentes.save()
   entrada.save() #salva os dados no banco
   return Response({'cadastro':'valido'})#Formato inválido significa login inválido
 return Response({'cadastro':'invalido','erro':'Dados Inválidos'})#Formato incorreto = cadastro inválido
  
@api_view(['POST'])
def CadastrarSaida(request):
 serializer = HistoricoSerializer(data = request.data)# A Saída usa o serializer do Histórico para que seja possível obter o valor do contribuidor
 if serializer.is_valid():# Se o serializer for válido o valor retornado é true ( Essa parte é obrigatória )
  valor = serializer.data
  if len(valor['placa'])!= 7:#Placa com número de caractéres diferente de 7
   return Response({'cadastro':'invalido','erro':'Placa Inválida'})#Placa Inválida
  data_registrar = str(int(round(time.time(),0)))
  saida = Saida(placa=valor['placa'],data_saida=data_registrar) # cria um objeto com os dados a serem inseridos
  teste = Pendentes.objects.filter(placa=valor['placa'])
  if len(teste) == 0: # Esse carro ainda não estacionou logo como sairia
   return Response({'cadastro':'invalido','erro':'Consta que o carro não estava estacionado.'})#Consta que o carro já está no estacionamento, logo não pode entrar denovo
  
  else: # O carro estava estacionado e agora saíu
   saida.save() # Registra a saída no banco de dados
   pendentes = Pendentes.objects.get(placa=valor['placa'])
   pendentes.data_saida = data_registrar 
   pendentes.save()# Cadastro do valor completo de pendentes
   valores_historico = Pendentes.objects.get(placa=valor['placa'])
   
   historico = Historico(placa = valores_historico.placa,data_entrada=valores_historico.data_entrada,data_saida=valores_historico.data_saida,contribuidor=valor['contribuidor'])
   historico.save() # Cadastro do valor do histórico
   valores_historico.delete() # Deleta o registro de Pendentes
   return Response({'cadastro':'valido'})#Formato inválido significa login inválido
  
 return Response({'cadastro':'invalido','erro':'Dados Inválidos'})#Formato incorreto = cadastro inválido

@api_view(['GET'])
def VerPendentes(request):
 valor = Pendentes.objects.all()
 serializer = PendentesSerializer(valor,many=True)
 return Response(serializer.data) # Retorna os dados do serializer

@api_view(['GET'])
def VerHistorico(request):
 valor = Historico.objects.all()
 serializer = HistoricoSerializer(valor,many=True)
 return Response(serializer.data) # Retorna os dados do serializer
 
