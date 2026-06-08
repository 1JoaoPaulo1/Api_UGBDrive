from rest_framework import serializers
from .models import Login,Entrada,Saida,Pendentes,Historico



class LoginSerializer(serializers.ModelSerializer):

    class Meta:
        model = Login
        fields = ['id','email', 'senha']
        


class EntradaSerializer(serializers.ModelSerializer):

    class Meta:
        model = Entrada
        fields = ['id', 'placa']#'data_entrada é colocada pelo programa depois, ou seja não vai ficar no serializer.'
        


class SaidaSerializer(serializers.ModelSerializer):

    class Meta:
        model = Saida
        fields = ['id', 'placa','data_saida']
        


class PendentesSerializer(serializers.ModelSerializer):

    class Meta:
        model = Pendentes
        fields = ['placa', 'data_entrada','data_saida']
        


class HistoricoSerializer(serializers.ModelSerializer):

    class Meta:
        model = Historico
        fields = ['id', 'placa','data_entrada','data_saida','contribuidor','permanencia']# Retirei a data_entrada  pois será adicionada pela view de saída
