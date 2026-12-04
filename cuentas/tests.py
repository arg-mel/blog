from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse


class PruebasRegistro(TestCase):
    def test_url_existe_en_ubicacion_correcta(self):
        respuesta = self.client.get('/cuentas/registro/')
        self.assertEqual(respuesta.status_code, 200)

    def test_vista_registro(self):
        respuesta = self.client.get(reverse('registro'))
        self.assertEqual(respuesta.status_code, 200)
        self.assertTemplateUsed(respuesta, 'registration/registro.html')

    def test_formulario_registro_inicia_sesion(self):
        respuesta = self.client.post(
            reverse('registro'),
            {
                'username': 'nuevousuario',
                'password1': 'Clave-segura-2026',
                'password2': 'Clave-segura-2026',
            },
        )
        self.assertRedirects(respuesta, reverse('inicio'))
        self.assertEqual(get_user_model().objects.count(), 1)
        self.assertEqual(get_user_model().objects.first().username, 'nuevousuario')
        # Reto: después de registrarse ya tiene la sesión iniciada
        respuesta = self.client.get(reverse('inicio'))
        self.assertContains(respuesta, 'Hola, nuevousuario')

    def test_registro_con_contrasena_debil(self):
        respuesta = self.client.post(
            reverse('registro'),
            {'username': 'nuevousuario', 'password1': '12345678', 'password2': '12345678'},
        )
        self.assertEqual(respuesta.status_code, 200)
        self.assertEqual(get_user_model().objects.count(), 0)


class PruebasSesion(TestCase):
    @classmethod
    def setUpTestData(cls):
        get_user_model().objects.create_user(
            username='usuarioprueba', password='Clave-segura-2026'
        )

    def test_iniciar_sesion(self):
        respuesta = self.client.post(
            reverse('login'),
            {'username': 'usuarioprueba', 'password': 'Clave-segura-2026'},
        )
        self.assertRedirects(respuesta, reverse('inicio'))
        respuesta = self.client.get(reverse('inicio'))
        self.assertContains(respuesta, 'Hola, usuarioprueba')

    def test_cerrar_sesion(self):
        self.client.login(username='usuarioprueba', password='Clave-segura-2026')
        respuesta = self.client.post(reverse('logout'))
        self.assertRedirects(respuesta, reverse('inicio'))
        respuesta = self.client.get(reverse('inicio'))
        self.assertContains(respuesta, 'Iniciar sesión')

    def test_cerrar_sesion_con_get_no_se_permite(self):
        respuesta = self.client.get(reverse('logout'))
        self.assertEqual(respuesta.status_code, 405)
