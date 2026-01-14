from django.contrib import admin

# Register your models here.
class TareaAdmin(admin.ModelAdmin):
    list_display = ['titulo', 'completado']
    list_editable = ['completado']
    search_fields = ['titulo']

from .models import Tarea  # Importa tu modelo

# Registra el modelo
admin.site.register(Tarea)