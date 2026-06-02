from django.contrib import admin
from .models import Login,Entrada,Saida,Pendentes,Historico
# Register your models here.
admin.site.register(Login)
admin.site.register(Entrada)
admin.site.register(Saida)
admin.site.register(Pendentes)
admin.site.register(Historico)
