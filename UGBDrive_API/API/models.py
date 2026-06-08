from django.db import models

# Create your models here.
class Login(models.Model):
 email = models.CharField(max_length=256,primary_key=True)
 senha = models.CharField(max_length=20)
 
class Entrada(models.Model):
 placa =  models.CharField(max_length=7)
 data_entrada = models.CharField()#int(round(time.time(),0))


class Saida(models.Model):
 placa =  models.CharField(max_length=7)
 data_saida = models.CharField()#int(round(time.time(),0))

class Pendentes(models.Model): # Tabela intermediária que quando completa gerará um registro na tabela "Historico":
 placa =  models.CharField(max_length=7,primary_key=True)
 data_entrada = models.CharField()#int(round(time.time(),0)) Esse campo não pode ser nulo pois quando primeiro se cria um registro em pendentes se passa a placa e a data de entrada. Quando o carro sai, um registro nesse banco é modificado. Identificado pela placa.
 data_saida = models.CharField(null=True)#int(round(time.time(),0))
 
 
class Historico(models.Model): # Quando um registro da tabela Pendentes é completo, cria-se um registro na tabela histórico e deleta-se o registro da tabela pendentes
 placa =  models.CharField(max_length=7)
 data_entrada = models.CharField(null=True)#int(round(time.time(),0))
 data_saida = models.CharField(null=True)#int(round(time.time(),0))
 permanencia = models.CharField(null=True)
 contribuidor = models.CharField(max_length=256)#Email do usuário logado
