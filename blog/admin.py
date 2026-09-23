from django.contrib import admin
from .models import Publicacion


class PublicacionAdmin(admin.ModelAdmin):
    list_display = ('titulo', 'autor', 'contenido')
   
    
admin.site.register(Publicacion, PublicacionAdmin)


# Register your models here.
