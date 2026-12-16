from django import forms
from .models import Tarea


class TareaForm(forms.ModelForm):
    class Meta:
        model = Tarea
        fields = [
            "titulo",
            "descripcion",
            "responsable",
            "fecha_limite",
            "estado",
        ]
        widgets = {
            "titulo": forms.TextInput(
                attrs={
                    "class": "form-control form-control-lg",
                    "placeholder": "Ej. Implementar vistas basadas en clases",
                }
            ),
            "descripcion": forms.Textarea(
                attrs={
                    "class": "form-control",
                    "rows": 4,
                    "placeholder": "Describe los detalles o requerimientos de la tarea...",
                }
            ),
            "responsable": forms.TextInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "Nombre del responsable",
                }
            ),
            "fecha_limite": forms.DateInput(
                format="%Y-%m-%d",
                attrs={
                    "class": "form-control",
                    "type": "date",
                },
            ),
            "estado": forms.Select(
                attrs={
                    "class": "form-select",
                }
            ),
        }

    def clean_titulo(self):
        titulo = (self.cleaned_data.get("titulo") or "").strip()
        if not titulo:
            raise forms.ValidationError("El título no puede estar vacío.")
        return titulo
