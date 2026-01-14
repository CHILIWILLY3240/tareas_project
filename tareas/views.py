from django.shortcuts import render
from .models import Tarea

def lista_tareas(request):
    tareas = Tarea.objects.all()
    return render(request, 'templates/home.html', {
        'tareas': tareas,
        'total_tareas': tareas.count()
    })