from django.urls import path
from .views import (
    VistaListaBlog,
    VistaDetalleBlog,
    VistaCreacionBlog,
    VistaEdicionBlog,
    VistaEliminacionBlog,
)

urlpatterns = [
    path('', VistaListaBlog.as_view(), name='inicio'),
    path('pub/<int:pk>/', VistaDetalleBlog.as_view(), name='detalle_publicacion'),
    path('pub/nvo/', VistaCreacionBlog.as_view(), name='nueva_publicacion'),
    path('pub/<int:pk>/editar/', VistaEdicionBlog.as_view(), name='edicion_publicacion'),
    path('pub/<int:pk>/eliminar/', VistaEliminacionBlog.as_view(), name='eliminacion_publicacion'),
]
