from django.test import TestCase
from django.contrib.auth import get_user_model
from django.urls import reverse
from .models import Publicacion



# Create your tests here.
class PruebasBlog(TestCase):
    @classmethod
    def setUpTestData(cls):
        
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

    def test_publicacion_listview(self):
        respuesta = self.client.get(reverse('inicio'))
        self.assertEqual(respuesta.status_code, 200)
        self.assertContains(respuesta, 'Excelente contenido')
        self.assertTemplateUsed(respuesta, 'inicio.html')

    def test_publicacion_detailview(self):
        respuesta = self.client.get(reverse('detalle_publicacion', kwargs=({'pk': self.publicacion.pk})))
        sin_respuesta = self.client.get('/pub/1000000/')
        self.assertEqual(respuesta.status_code, 200)
        self.assertEqual(sin_respuesta.status_code, 404)
        self.assertContains(respuesta, 'Un buen titulo')
        self.assertTemplateUsed(respuesta, 'detalle_publicacion.html')

    def test_vista_creacion_publicacion(self):
        respuesta = self.client.post(reverse('nueva_publicacion'), {
            'titulo': 'Nuevo titulo',
            'contenido': 'Nuevo contenido',
            'autor': self.user.id,
        })
        self.assertEqual(respuesta.status_code, 302)
        publicacion = Publicacion.objects.get(titulo='Nuevo titulo')
        self.assertRedirects(respuesta, publicacion.get_absolute_url())
        self.assertEqual(publicacion.contenido, 'Nuevo contenido')

    def test_vista_creacion_publicacion_sin_titulo(self):
        respuesta = self.client.post(reverse('nueva_publicacion'), {
            'titulo': '',
            'contenido': 'Nuevo contenido',
            'autor': self.user.id,
        })
        self.assertEqual(respuesta.status_code, 200)
        self.assertContains(respuesta, 'Este campo es obligatorio.')
        self.assertEqual(Publicacion.objects.count(), 1)

    def test_formulario_creacion_muestra_ayuda(self):
        respuesta = self.client.get(reverse('nueva_publicacion'))
        self.assertEqual(respuesta.status_code, 200)
        self.assertContains(respuesta, 'csrfmiddlewaretoken')
        self.assertContains(respuesta, 'Máximo 200 caracteres.')

    def test_vista_edicion_publicacion(self):
        respuesta = self.client.post(
            reverse('edicion_publicacion', kwargs={'pk': self.publicacion.pk}),
            {
                'titulo': 'Titulo actualizado',
                'contenido': 'Texto actualizado',
            },
        )
        self.assertEqual(respuesta.status_code, 302)
        self.publicacion.refresh_from_db()
        self.assertEqual(self.publicacion.titulo, 'Titulo actualizado')
        self.assertEqual(self.publicacion.contenido, 'Texto actualizado')

    def test_vista_eliminar_publicacion(self):
        respuesta = self.client.post(
            reverse('eliminacion_publicacion', kwargs={'pk': self.publicacion.pk}),
        )
        self.assertRedirects(respuesta, reverse('inicio'))
        self.assertFalse(Publicacion.objects.filter(pk=self.publicacion.pk).exists())

    def test_vista_eliminar_publicacion_get_no_borra(self):
        respuesta = self.client.get(
            reverse('eliminacion_publicacion', kwargs={'pk': self.publicacion.pk}),
        )
        self.assertEqual(respuesta.status_code, 200)
        self.assertContains(respuesta, 'Seguro que quieres eliminar')
        self.assertTrue(Publicacion.objects.filter(pk=self.publicacion.pk).exists())

    def test_enlace_editar_en_inicio(self):
        respuesta = self.client.get(reverse('inicio'))
        self.assertContains(
            respuesta,
            reverse('edicion_publicacion', kwargs={'pk': self.publicacion.pk}),
        )

    def test_enlace_volver_al_inicio(self):
        respuesta = self.client.get(reverse('detalle_publicacion', kwargs={'pk': self.publicacion.pk}))
        self.assertContains(respuesta, 'Volver al inicio')
        self.assertContains(respuesta, f'href="{reverse("inicio")}"')
