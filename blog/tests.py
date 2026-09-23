from django.test import TestCase
from django.contrib.auth import get_user_model
from .models import Publicacion



# Create your tests here.
class PruebasBlog(TestCase):
    @classmethod
    def setUpTestData(cls):
        # Crear un usuario de prueba
        cls.user = get_user_model().objects.create_user(
            username='usuarioprueba',
            email='prueba@gmail.com',
            password='secreto'
        )

        # Crear una publicación de prueba
        cls.publicacion = Publicacion.objects.create(
            titulo='Un buen titulo',
            contenido='Excelente contenido',
            autor=cls.user,
        )

    def test_modelo_publicacion(self):
        self.assertEqual(self.publicacion.titulo, 'Un buen titulo')
        self.assertEqual(self.publicacion.contenido, 'Excelente contenido')
        self.assertEqual(self.publicacion.autor.username,'usuarioprueba')
        self.assertEqual(str(self.publicacion), 'Un buen titulo')
        self.assertEqual(self.publicacion.get_absolute_url(), '/pub/1/')