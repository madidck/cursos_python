from django.shortcuts import render

# Create your views here.
from .models import Cursos 
def registros(request):
    cursos = Cursos.objects.all()
    return render(request, 'principal.html', {'cursos': cursos})