from django.contrib import messages
from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin
from django.contrib.messages.views import SuccessMessageMixin
from django.urls import reverse_lazy
from django.views.generic import (
    CreateView,
    DeleteView,
    DetailView,
    ListView,
    TemplateView,
    UpdateView,
)
from drf_yasg import openapi
from drf_yasg.utils import swagger_auto_schema
from rest_framework.permissions import DjangoModelPermissions, IsAuthenticated
from rest_framework.response import Response
from rest_framework.viewsets import ModelViewSet

from .forms import TareaForm
from .models import Tarea
from .serializers import TareaSerializer

estado_param = openapi.Parameter(
    "estado",
    openapi.IN_QUERY,
    description="Filtra tareas por estado (pendiente, en_progreso, completada)",
    type=openapi.TYPE_STRING,
    required=False,
)
q_param = openapi.Parameter(
    "q",
    openapi.IN_QUERY,
    description="Busca tareas por coincidencia en el título",
    type=openapi.TYPE_STRING,
    required=False,
)


class InicioView(TemplateView):
    """Vista pública principal con resumen y acceso directo al sistema."""
    template_name = "index.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        tareas = Tarea.objects.all()
        context["total_tareas"] = tareas.count()
        context["pendientes"] = tareas.filter(estado="pendiente").count()
        context["en_progreso"] = tareas.filter(estado="en_progreso").count()
        context["completadas"] = tareas.filter(estado="completada").count()
        context["ultimas_tareas"] = tareas.order_by("-fecha_creacion")[:5]
        return context


class TareaListView(LoginRequiredMixin, PermissionRequiredMixin, ListView):
    model = Tarea
    template_name = "tareas/tarea_list.html"
    context_object_name = "tareas"
    ordering = ["-fecha_creacion"]
    permission_required = "tareas.view_tarea"
    raise_exception = True

    def get_queryset(self):
        queryset = super().get_queryset()
        estado = self.request.GET.get("estado", "").strip()
        q = self.request.GET.get("q", "").strip()
        if estado:
            queryset = queryset.filter(estado=estado)
        if q:
            queryset = queryset.filter(titulo__icontains=q)
        return queryset


class TareaDetailView(LoginRequiredMixin, PermissionRequiredMixin, DetailView):
    model = Tarea
    template_name = "tareas/tarea_detail.html"
    context_object_name = "tarea"
    permission_required = "tareas.view_tarea"
    raise_exception = True


class TareaCreateView(LoginRequiredMixin, PermissionRequiredMixin, SuccessMessageMixin, CreateView):
    model = Tarea
    form_class = TareaForm
    template_name = "tareas/tarea_form.html"
    success_url = reverse_lazy("tareas:lista")
    success_message = "Tarea '%(titulo)s' creada correctamente."
    permission_required = "tareas.add_tarea"
    raise_exception = True


class TareaUpdateView(LoginRequiredMixin, PermissionRequiredMixin, SuccessMessageMixin, UpdateView):
    model = Tarea
    form_class = TareaForm
    template_name = "tareas/tarea_form.html"
    success_url = reverse_lazy("tareas:lista")
    success_message = "Tarea '%(titulo)s' actualizada correctamente."
    permission_required = "tareas.change_tarea"
    raise_exception = True


class TareaDeleteView(LoginRequiredMixin, PermissionRequiredMixin, DeleteView):
    model = Tarea
    template_name = "tareas/tarea_confirm_delete.html"
    context_object_name = "tarea"
    success_url = reverse_lazy("tareas:lista")
    permission_required = "tareas.delete_tarea"
    raise_exception = True

    def form_valid(self, form):
        messages.success(
            self.request,
            f"Tarea '{self.object.titulo}' eliminada correctamente.",
        )
        return super().form_valid(form)


class TareaViewSet(ModelViewSet):
    queryset = Tarea.objects.all().order_by("-fecha_creacion")
    serializer_class = TareaSerializer
    permission_classes = [IsAuthenticated, DjangoModelPermissions]

    @swagger_auto_schema(
        manual_parameters=[estado_param, q_param],
        responses={
            200: TareaSerializer(many=True),
            401: "No autenticado",
            403: "Sin permisos suficientes",
        },
    )
    def list(self, request, *args, **kwargs):
        queryset = self.filter_queryset(self.get_queryset())
        estado = request.query_params.get("estado", "").strip()
        q = request.query_params.get("q", "").strip()
        if estado:
            queryset = queryset.filter(estado=estado)
        if q:
            queryset = queryset.filter(titulo__icontains=q)
        page = self.paginate_queryset(queryset)
        if page is not None:
            serializer = self.get_serializer(page, many=True)
            return self.get_paginated_response(serializer.data)
        serializer = self.get_serializer(queryset, many=True)
        return Response(serializer.data)

    @swagger_auto_schema(responses={201: TareaSerializer, 400: "Datos inválidos", 401: "No autenticado", 403: "Sin permisos"})
    def create(self, request, *args, **kwargs):
        return super().create(request, *args, **kwargs)

    @swagger_auto_schema(responses={200: TareaSerializer, 401: "No autenticado", 403: "Sin permisos", 404: "No encontrado"})
    def retrieve(self, request, *args, **kwargs):
        return super().retrieve(request, *args, **kwargs)

    @swagger_auto_schema(responses={200: TareaSerializer, 400: "Datos inválidos", 401: "No autenticado", 403: "Sin permisos", 404: "No encontrado"})
    def update(self, request, *args, **kwargs):
        return super().update(request, *args, **kwargs)

    @swagger_auto_schema(responses={200: TareaSerializer, 400: "Datos inválidos", 401: "No autenticado", 403: "Sin permisos", 404: "No encontrado"})
    def partial_update(self, request, *args, **kwargs):
        return super().partial_update(request, *args, **kwargs)

    @swagger_auto_schema(responses={204: "Eliminado correctamente", 401: "No autenticado", 403: "Sin permisos", 404: "No encontrado"})
    def destroy(self, request, *args, **kwargs):
        return super().destroy(request, *args, **kwargs)
