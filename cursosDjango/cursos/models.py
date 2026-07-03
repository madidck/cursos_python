from django.db import models
from  ckeditor.fields import RichTextField
class Cursos(models.Model): 
    titulo = models.CharField(max_length=150, verbose_name="Nombre de la Convocatoria")
    descripcion = models.TextField(verbose_name="Descripción detallada")
    cupo_maximo = models.IntegerField(verbose_name="Cupo máximo de alumnos")
    imagen = models.ImageField(null=True, blank=True, upload_to="fotos", verbose_name="Fotografia")
    instructor = models.CharField(max_length=100, null=True, blank=True, verbose_name="Instructor a cargo")
    nivel = models.CharField(max_length=50, null=True, blank=True, verbose_name="Nivel del curso")
    duracion = models.CharField(max_length=50, null=True, blank=True, verbose_name="Duración (ej. 4 semanas)")
    precio = models.DecimalField(max_digits=8, decimal_places=2, null=True, blank=True, verbose_name="Precio ($)")
        
    created = models.DateTimeField(auto_now_add=True) 
    updated = models.DateTimeField(auto_now=True) 
    
    class Meta:
        verbose_name = "Curso"
        verbose_name_plural = "Cursos"
        ordering = ["created"] 
    
    def __str__(self):
        return self.titulo


class Actividad(models.Model):
    clave = models.AutoField(primary_key=True,verbose_name="Clave de la actividad")
    curso = models.ForeignKey(Cursos, on_delete=models.CASCADE,verbose_name="Nombre del curso")
    created = models.DateTimeField(auto_now_add=True,verbose_name="Fecha de creación")
    descripcion = RichTextField(verbose_name="Descripción de la actividad")
    class Meta:
        verbose_name="Actividad"
        verbose_name_plural="Actividades"
        ordering = ["-created"]
        
    def __str__(self):
        
        return self.curso.titulo