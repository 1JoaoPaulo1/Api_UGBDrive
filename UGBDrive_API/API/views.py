import time
from django.shortcuts import render
#from rest_framework import viewsets
from rest_framework.response import Response
from rest_framework.decorators import api_view
from .models import Login,Entrada,Saida,Pendentes,Historico
from .serializers import LoginSerializer,EntradaSerializer,SaidaSerializer,PendentesSerializer,HistoricoSerializer

# Create your views here.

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
  data_registrar = time.localtime(time.time()) #Antigamente era str(int(round(time.time(),0))) mas agora utiliza-se time.localtime() para extrair dia/mês/ano hh:mm:ss
  data_registrar =  f'{data_registrar[2]}/{data_registrar[1]}/{data_registrar[0]} {data_registrar[3]}:{data_registrar[4]}:{data_registrar[5]}'# d/m/aaaa hh/mm/ss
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
  data_registrar = time.localtime(time.time()) #Antigamente era str(int(round(time.time(),0))) mas agora utiliza-se time.localtime() para extrair dia/mês/ano hh:mm:ss
  data_registrar =  f'{data_registrar[2]}/{data_registrar[1]}/{data_registrar[0]} {data_registrar[3]}:{data_registrar[4]}:{data_registrar[5]}'# d/m/aaaa hh/mm/ss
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
   tempo_permanencia_mes = ((int(valores_historico.data_saida.split(' ')[0].split('/')[2])-int(valores_historico.data_entrada.split(' ')[0].split('/')[2]))*12)+( int(valores_historico.data_saida.split(' ')[0].split('/')[1]))-(int(valores_historico.data_entrada.split(' ')[0].split('/')[1])) #Transforma o exedente do ano em mês e soma com o valor em mês.
   tempo_permanencia_dia = (int(valores_historico.data_saida.split(' ')[0].split('/')[0]))-(int(valores_historico.data_entrada.split(' ')[0].split('/')[0])) # Calcula  apermanência em dias
   tempo_permanencia_hora =(int(valores_historico.data_saida.split(' ')[1].split(':')[0]))-(int(valores_historico.data_entrada.split(' ')[1].split(':')[0]))
   while tempo_permanencia_hora <0:
    tempo_permanencia_hora = tempo_permanencia_hora + 24
    tempo_permanencia_dia = tempo_permanencia_dia - 1
   while tempo_permanencia_dia < 0:
    if tempo_permanencia_mes >= 0:
     tempo_permanencia_dia = tempo_permanencia_dia + 30
     tempo_permanencia_mes = tempo_permanencia_mes - 1
    else:
     break# mês < 0
    
   if tempo_permanencia_dia < 0 and tempo_permanencia_mes < 0:# Nesse caso tudo deu errado, então não tem como se resolver
    deletar_pendentes = Pendentes.objects.get(placa=valor['placa'])# Se prepara para deletar o registro pendentes
    deletar_saida = Saida.objects.get(placa=valor['placa'])# E o registro da saída que foi criado
    criar_pendente_novo = Pendentes(placa = valor['placa'],data_entrada=valores_historico.data_entrada) #Também é preparado o novo pendentes que será criado no lugar, porém sem a data de saída.
    deletar_pendentes.delete()
    deletar_saida.delete()
    criar_pendente_novo.save()
    return Response({'cadastro':'invalido','erro':'Dados Inválidos'})    

   permanecer = f'horas: {tempo_permanencia_hora} dias: {tempo_permanencia_dia} meses: {tempo_permanencia_mes}'  
   historico = Historico(placa = valores_historico.placa,data_entrada=valores_historico.data_entrada,data_saida=valores_historico.data_saida,contribuidor=valor['contribuidor'],permanencia = permanecer)
   historico.save() # Cadastro do valor do histórico
   valores_historico.delete() # Deleta o registro de Pendentes
   return Response({'cadastro':'valido'})#Formato inválido significa login inválido
  
 return Response({'cadastro':'invalido','erro':'Dados Inválidos'})#Formato incorreto = cadastro inválido

@api_view(['GET'])
def VerPendentes(request):
 valor = Pendentes.objects.all()
 serializer = PendentesSerializer(valor,many=True)
 return Response(serializer.data) # Retorna os dados do serializer

@api_view(['GET','POST'])
def VerHistorico(request):
 
 if request.method =="GET":
  
  valor = Historico.objects.all()
  serializer = HistoricoSerializer(valor,many=True)
  return Response(serializer.data) # Retorna os dados do serializer
 
 else: 
  extrair = request.data # extrair recebe um dicionario no seguinte formato: {"escolha":"valor","dados":[]}#caso dados sejam necessários
  
  if "escolha" not in extrair:
   return Response({'busca':'invalida','erro':'A formatação dos dados enviados está incorreta'})
  
  if extrair['escolha'] =='hoje':
   buscar = time.localtime(time.time()) # Busca o tempo local formatado
   buscar = f'{buscar[2]}/{buscar[1]}/{buscar[0]}'
   print(buscar)
   valor = Historico.objects.filter(data_saida__contains=buscar)#esse__contains é o equivalente do like no sql %{valor que você escreve depois do igual}%
   serializer = HistoricoSerializer(valor,many=True)
   return Response(serializer.data) # Retorna os dados do serializer
  
  elif extrair['escolha'] =='entre': # formato: {"escolha":"entre","data_entrada":"data com formato d/m/aaaa h","data_saida":"data com formato d/m/aaaa h"}
   entrada = extrair['data_entrada']
   saida = extrair['data_saida']
   temp_e = entrada.split(' ')#separa a data e hora da entrada
   temp_s = saida.split(' ')#separa a data e hora da saida

   hora_e = temp_e[1]
   hora_e = hora_e.split(':')
   hora_e = hora_e[0] # hora da entrada

   hora_s = temp_s[1]
   hora_s = hora_s.split(':')
   hora_s = hora_s[0] #hora da saida

   temp_e = temp_e[0] # seleciona o dia/mês/ano da entrada
   temp_s = temp_s[0] # seleciona o dia/mês/ano da saida

   temp_e = temp_e.split('/')# separa o dia mês e ano da entrada
   temp_s = temp_s.split('/')# separa o dia mês e ano da saida

   dia_e = temp_e[0] # dia de entrada
   dia_s = temp_s[0] # dia de saída

   mes_e = temp_e[1] # mês de entrada
   mes_s = temp_s[1] # mês de saída

   ano_e = temp_e[2] # Ano de entrada
   ano_s = temp_s[2] # Ano de saída
   
   
   
   filtro = [] # Esse filtro irá passar por 4 etapas: ano,mês,dia e hora nessa ordem.
   valor = Historico.objects.all()
   
   for a in valor: # percorre o valor filtrando por ano
    if int(ano_e) > int(a.data_entrada.split(' ')[0].split('/')[2]) or int(ano_s) < int(a.data_saida.split(' ')[0].split('/')[2]): # acabei de descobrir que tem como formatar o texto em uma linha ali separa-se em espaço e seleciona o dia mês e ano, após isso se separa por / e é selecionado o 2, que é o ano
     pass
    else:
     filtro.append(a)
   filtro2 = []
   for m in filtro:# filtrando pelo mês
    if ano_e == m.data_entrada.split(' ')[0].split('/')[2] and ano_s == m.data_saida.split(' ')[0].split('/')[2]:
     if int(mes_e) > int(m.data_entrada.split(' ')[0].split('/')[1]) or int(mes_s) < int(m.data_saida.split(' ')[0].split('/')[1]):# O ano de entrada e de saída são diferentes, ambos os testes são necessários.
      pass
     else:
      filtro2.append(m)
      
    elif ano_e != m.data_entrada.split(' ')[0].split('/')[2] and ano_s == m.data_saida.split(' ')[0].split('/')[2]:# O ano de entrada é diferente, logo o teste do mês da data de entrada é desnecessário
     if int(mes_s) < int(m.data_saida.split(' ')[0].split('/')[1]):
      pass
     else:
      filtro2.append(m)

    elif ano_e == m.data_entrada.split(' ')[0].split('/')[2] and ano_s != m.data_saida.split(' ')[0].split('/')[2]: # O ano de saída é diferente, logo o teste do mês data de sapida é desnecessária
     if int(mes_e) > int(m.data_entrada.split(' ')[0].split('/')[1]):
      pass
     else:
      filtro2.append(m)


    else: # Ambos o ano de entrada e ano de saída são diferentes, logo esse teste é desnecessário
     filtro2.append(m)
      
   filtro3 = []
   
   for d in filtro2:# filtrando pelo dia
    print('dia_entrada:',dia_e)
    print('dia_saida:',dia_s)
    print('dia_e_registro',d.data_entrada.split(' ')[0].split('/')[0])
    print('dia_s_registro',d.data_saida.split(' ')[0].split('/')[0])
    print('dia_registro_entrada',d.data_entrada.split(' ')[0].split('/')[1])
    if (ano_e == d.data_entrada.split(' ')[0].split('/')[2] and  mes_e == d.data_entrada.split(' ')[0].split('/')[1]) and (ano_s == d.data_saida.split(' ')[0].split('/')[2] and  mes_s == d.data_saida.split(' ')[0].split('/')[1]): # O ano e o mês são iguais a formatação é necessária
     if int(dia_e) > int(d.data_entrada.split(' ')[0].split('/')[0]) or int(dia_s) < int(d.data_saida.split(' ')[0].split('/')[0]):
      pass
     else:
      filtro3.append(d)

    elif (ano_e != d.data_entrada.split(' ')[0].split('/')[2] or  mes_e != d.data_entrada.split(' ')[0].split('/')[1]) and (ano_s == d.data_saida.split(' ')[0].split('/')[2] and  mes_s == d.data_saida.split(' ')[0].split('/')[1]): # Caso o ano ou o mês de entrada sejam diferentes a formatação da entrada é desnecessária.
     if int(dia_s) < int(d.data_saida.split(' ')[0].split('/')[0]):
      pass
     else:
      filtro3.append(d)

    elif (ano_e == d.data_entrada.split(' ')[0].split('/')[2] and  mes_e == d.data_entrada.split(' ')[0].split('/')[1]) and (ano_s != d.data_saida.split(' ')[0].split('/')[2] or  mes_s != d.data_saida.split(' ')[0].split('/')[1]): # Caso o ano ou o mês de saída sejam iguais a formatação da saída é desnecessária
     if int(dia_e) > int(d.data_entrada.split(' ')[0].split('/')[0]):
      pass
     else:
      filtro3.append(d)
      
    else:# Caso o ano ou o mês sejam diferentes tanto na entrada quanto na saída, a formatação é desnecessária.
     filtro3.append(d)
      
   filtro4 = []  
   for h in filtro3:# filtrando pelo dia
    if (ano_e == h.data_entrada.split(' ')[0].split('/')[2] and  mes_e == h.data_entrada.split(' ')[0].split('/')[1] and  dia_e == h.data_entrada.split(' ')[0].split('/')[0]) and (ano_s == h.data_saida.split(' ')[0].split('/')[2] and  mes_s == h.data_saida.split(' ')[0].split('/')[1] and dia_s == h.data_saida.split(' ')[0].split('/')[0]): # O ano, o mês e o dia são iguais logo a formatação é necessária
     if int(hora_e) > int(h.data_entrada.split(' ')[1].split(':')[0]) or int(hora_s) < int(h.data_saida.split(' ')[1].split(':')[0]):
      pass
     else:
      filtro4.append(h)

    elif (ano_e != h.data_entrada.split(' ')[0].split('/')[2] or  mes_e != h.data_entrada.split(' ')[0].split('/')[1] or  dia_e != h.data_entrada.split(' ')[0].split('/')[0]) and (ano_s == h.data_saida.split(' ')[0].split('/')[2] and  mes_s == h.data_saida.split(' ')[0].split('/')[1] and dia_s == h.data_saida.split(' ')[0].split('/')[0]): # O ano uo mês uo dia são diferentes [do valor buscado] logo a formatação da entrada é desnecessária
     if int(hora_s) < int(h.data_saida.split(' ')[1].split(':')[0]):
      pass
     else:
      filtro4.append(h)

    elif (ano_e == h.data_entrada.split(' ')[0].split('/')[2] and  mes_e == h.data_entrada.split(' ')[0].split('/')[1] and  dia_e == h.data_entrada.split(' ')[0].split('/')[0]) and (ano_s != h.data_saida.split(' ')[0].split('/')[2] or  mes_s != h.data_saida.split(' ')[0].split('/')[1] or dia_s != h.data_saida.split(' ')[0].split('/')[0]): # O ano uo mês uo dia são diferentes [do valor buscado] logo a formatação da saída é desnecessária
     if int(hora_e) > int(h.data_entrada.split(' ')[1].split(':')[0]):
      pass
     else:
      filtro4.append(h)

    else: # o dia, mês e ano tanto da entrada quanto da saída são diferentes dos valores pesquisados, logo, a formatação é desnecessária.
     filtro4.append(h)
     
   serializer = HistoricoSerializer(filtro4,many=True)
   print(valor,'\n')
   print(filtro,'\n')
   print(filtro2,'\n')
   print(filtro3,'\n')
   print(filtro4,'\n')
   
   return Response(serializer.data)
  return Response({'busca':'invalida','erro':'Dados incorretos na escolha'})
