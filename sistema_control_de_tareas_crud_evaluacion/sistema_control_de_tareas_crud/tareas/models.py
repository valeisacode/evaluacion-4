from django.db import models


class Tarea(models.Model):
    ESTADOS = [
        ("pendiente", "Pendiente"),
        ("en_progreso", "En progreso"),
        ("completada", "Completada"),
    ]

    titulo = models.CharField(max_length=150, verbose_name="Título")
    descripcion = models.TextField(blank=True, verbose_name="Descripción")
    responsable = models.CharField(max_length=100, blank=True, verbose_name="Responsable")
    fecha_creacion = models.DateTimeField(auto_now_add=True, verbose_name="Fecha de creación")
    fecha_limite = models.DateField(null=True, blank=True, verbose_name="Fecha límite")
    estado = models.CharField(
        max_length=20,
        choices=ESTADOS,
        default="pendiente",
        verbose_name="Estado",
    )

    class Meta:
        ordering = ["-fecha_creacion"]
        verbose_name = "Tarea"
        verbose_name_plural = "Tareas"

    def __str__(self):
        return self.titulo
