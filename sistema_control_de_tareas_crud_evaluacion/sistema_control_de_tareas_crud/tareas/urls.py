from django.urls import include, path
from rest_framework.routers import DefaultRouter

from .views import (
    InicioView,
    TareaCreateView,
    TareaDeleteView,
    TareaDetailView,
    TareaListView,
    TareaUpdateView,
    TareaViewSet,
)

app_name = "tareas"

router = DefaultRouter()
router.register("tareas", TareaViewSet, basename="tarea")

urlpatterns = [
    path("", InicioView.as_view(), name="inicio"),
    path("tareas/", TareaListView.as_view(), name="lista"),
    path("tareas/nueva/", TareaCreateView.as_view(), name="crear"),
    path("tareas/<int:pk>/", TareaDetailView.as_view(), name="detalle"),
    path("tareas/<int:pk>/editar/", TareaUpdateView.as_view(), name="editar"),
    path("tareas/<int:pk>/eliminar/", TareaDeleteView.as_view(), name="eliminar"),
    path("api/", include(router.urls)),
]
