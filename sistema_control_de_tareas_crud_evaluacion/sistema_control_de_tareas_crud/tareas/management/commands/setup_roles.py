from django.contrib.auth.models import Group, Permission
from django.contrib.contenttypes.models import ContentType
from django.core.management.base import BaseCommand
from tareas.models import Tarea


class Command(BaseCommand):
    help = "Crea los grupos y asigna permisos CRUD sobre Tarea"

    def handle(self, *args, **options):
        content_type = ContentType.objects.get_for_model(Tarea)
        permisos_crud = Permission.objects.filter(
            content_type=content_type,
            codename__in=["view_tarea", "add_tarea", "change_tarea", "delete_tarea"],
        )
        permiso_lectura = permisos_crud.filter(codename="view_tarea")

        administrador_tareas, _ = Group.objects.get_or_create(name="AdministradorTareas")
        lector_tareas, _ = Group.objects.get_or_create(name="LectorTareas")

        administrador_tareas.permissions.set(permisos_crud)
        lector_tareas.permissions.set(permiso_lectura)

        self.stdout.write(
            self.style.SUCCESS(
                "Grupos 'AdministradorTareas' (CRUD completo) y 'LectorTareas' (solo lectura) configurados."
            )
        )
