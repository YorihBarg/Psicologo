from django.urls import path

from .views import *

urlpatterns = [

    path("", AgendamentoListView.as_view(), name="agendamentos_lista"),

    path("novo/", AgendamentoCreateView.as_view(), name="agendamento_novo"),

    path("<int:pk>/editar/", AgendamentoUpdateView.as_view(), name="agendamento_editar"),

    path("<int:pk>/excluir/", AgendamentoDeleteView.as_view(), name="agendamento_excluir"),

]