from django.urls import path
from .views import *

urlpatterns = [

    path("", ConsultaListView.as_view(), name="consultas_lista"),

    path("nova/", ConsultaCreateView.as_view(), name="consulta_nova"),

    path("<int:pk>/editar/", ConsultaUpdateView.as_view(), name="consulta_editar"),

    path(
    "realizar/<int:agendamento_id>/", realizar_consulta, name="consulta_realizar",),
]