from django.urls import path

from .views import (
    PacienteListView,
    PacienteCreateView,
    PacienteUpdateView,
    PacienteDeleteView,
)

urlpatterns = [

    path("", PacienteListView.as_view(), name="pacientes_lista"),

    path("novo/", PacienteCreateView.as_view(), name="paciente_novo"),

    path("<int:pk>/editar/", PacienteUpdateView.as_view(), name="paciente_editar"),

    path("<int:pk>/excluir/", PacienteDeleteView.as_view(), name="paciente_excluir"),

]