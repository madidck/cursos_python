from django.contrib import admin
from .models import Cursos,Actividad

class CursosAdmin(admin.ModelAdmin):
    list_display = ('titulo', 'instructor', 'nivel', 'precio', 'cupo_maximo', 'created')
    search_fields = ('titulo', 'descripcion', 'instructor')
    date_hierarchy = 'created'
    list_filter = ('created', 'nivel', 'precio')

    readonly_fields = ('created', 'updated')

admin.site.register(Cursos, CursosAdmin)

class AdministrarActividad(admin.ModelAdmin):
    list_display=('clave','curso','created')
    search_fields=('clave','curso__titulo')
    date_hierarchy='created'
    readonly_fields=('created', 'clave')

admin.site.register(Actividad, AdministrarActividad)