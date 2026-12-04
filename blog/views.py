#from django.shortcuts import render, get_object_or_404
#from .models import Publicacion

#def lista_publicaciones(request):
 #   publicaciones = Publicacion.objects.all()
  #  return render(request, 'inicio.html', {'publicaciones': publicaciones})
## Create your views here.

#def detalle_publicacion(request, pk):
 #   publicacion = get_object_or_404(Publicacion, pk=pk)
  #  return render(request, 'detalle_publicacion.html', {'publicaciones': publicacion})

from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import ListView, DetailView
from django.views.generic.edit import CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from .models import Publicacion

class VistaListaBlog(ListView):
    model = Publicacion
    template_name = 'inicio.html'
    context_object_name = 'publicaciones'
    

class VistaDetalleBlog(DetailView):
    model = Publicacion
    template_name = 'detalle_publicacion.html'


class VistaCreacionBlog(LoginRequiredMixin, CreateView):
    model = Publicacion
    template_name = 'nueva_publicacion.html'
    fields = ['titulo', 'contenido']

    def form_valid(self, form):
        # El autor es el usuario con sesión, no se elige en el formulario
        form.instance.autor = self.request.user
        return super().form_valid(form)

class VistaEdicionBlog(LoginRequiredMixin, UpdateView):
    model = Publicacion
    template_name = 'edicion_publicacion.html'
    fields = ['titulo', 'contenido']  # el autor no cambia al editar

class VistaEliminacionBlog(LoginRequiredMixin, DeleteView):
    model = Publicacion
    template_name = 'eliminar_publicacion.html'
    success_url = reverse_lazy('inicio')
#list view
#multipleObjectTemplateResponseMixin
#TemplateResponseMixin
#BaseListView
#MultipleObjectMixin
#contecxtMixin
#view 