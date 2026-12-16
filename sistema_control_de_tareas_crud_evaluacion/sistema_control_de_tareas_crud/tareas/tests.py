from django.contrib.auth.models import Group, Permission, User
from django.contrib.contenttypes.models import ContentType
from django.test import TestCase
from django.urls import reverse
from .models import Tarea


class TareaCRUDTests(TestCase):
    def setUp(self):
        content_type = ContentType.objects.get_for_model(Tarea)
        permisos_crud = Permission.objects.filter(
            content_type=content_type,
            codename__in=["view_tarea", "add_tarea", "change_tarea", "delete_tarea"],
        )
        permiso_lectura = permisos_crud.filter(codename="view_tarea")

        self.grupo_admin = Group.objects.create(name="AdministradorTareas")
        self.grupo_admin.permissions.set(permisos_crud)

        self.grupo_lector = Group.objects.create(name="LectorTareas")
        self.grupo_lector.permissions.set(permiso_lectura)

        self.usuario_admin = User.objects.create_user(username="admin_tareas", password="PasswordSeguro123!")
        self.usuario_admin.groups.add(self.grupo_admin)

        self.usuario_lector = User.objects.create_user(username="lector_tareas", password="PasswordSeguro123!")
        self.usuario_lector.groups.add(self.grupo_lector)

        self.tarea = Tarea.objects.create(
            titulo="Tarea de prueba",
            descripcion="Descripción inicial",
            responsable="Ana",
            estado="pendiente",
        )

    def test_vista_inicio(self):
        response = self.client.get(reverse("tareas:inicio"))
        self.assertEqual(response.status_code, 200)

    def test_lista_tareas_requiere_login(self):
        response = self.client.get(reverse("tareas:lista"))
        self.assertEqual(response.status_code, 302)

    def test_lista_tareas_autorizada(self):
        self.client.login(username="lector_tareas", password="PasswordSeguro123!")
        response = self.client.get(reverse("tareas:lista"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Tarea de prueba")

    def test_crear_tarea_denegado_sin_permiso(self):
        self.client.login(username="lector_tareas", password="PasswordSeguro123!")
        response = self.client.post(
            reverse("tareas:crear"),
            {"titulo": "No debería crearse", "descripcion": "Sin permiso", "responsable": "Lector", "estado": "pendiente"},
        )
        self.assertEqual(response.status_code, 403)

    def test_crear_editar_y_eliminar_tarea_autorizado(self):
        self.client.login(username="admin_tareas", password="PasswordSeguro123!")
        resp_crear = self.client.post(
            reverse("tareas:crear"),
            {"titulo": "Nueva tarea test", "descripcion": "Detalle", "responsable": "Carlos", "estado": "en_progreso"},
        )
        self.assertEqual(resp_crear.status_code, 302)
        tarea_creada = Tarea.objects.get(titulo="Nueva tarea test")

        resp_editar = self.client.post(
            reverse("tareas:editar", args=[tarea_creada.pk]),
            {"titulo": "Tarea editada", "descripcion": "Actualizada", "responsable": "Ana", "estado": "completada"},
        )
        self.assertEqual(resp_editar.status_code, 302)
        tarea_creada.refresh_from_db()
        self.assertEqual(tarea_creada.titulo, "Tarea editada")

        resp_eliminar = self.client.post(reverse("tareas:eliminar", args=[tarea_creada.pk]))
        self.assertEqual(resp_eliminar.status_code, 302)
        self.assertFalse(Tarea.objects.filter(pk=tarea_creada.pk).exists())
