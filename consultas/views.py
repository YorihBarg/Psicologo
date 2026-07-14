from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView, UpdateView
from django.shortcuts import redirect, get_object_or_404
from agendamentos.models import Agendamento
from .models import Consulta
from .forms import ConsultaForm
from django.contrib.auth.decorators import user_passes_test
from django.utils.decorators import method_decorator
from config.core.permissoes import profissional
# Create your views here.

@method_decorator(
    user_passes_test(profissional),
    name="dispatch"
)
class ConsultaListView(ListView):

    model = Consulta

    template_name = "consultas/lista.html"

    context_object_name = "consultas"

@method_decorator(
    user_passes_test(profissional),
    name="dispatch"
)
class ConsultaCreateView(CreateView):

    model = Consulta

    form_class = ConsultaForm

    template_name = "consultas/form.html"

    success_url = reverse_lazy("consultas_lista")

    def form_valid(self, form):

        form.instance.profissional = self.request.user

        return super().form_valid(form)

@method_decorator(
    user_passes_test(profissional),
    name="dispatch"
)
class ConsultaUpdateView(UpdateView):

    model = Consulta

    form_class = ConsultaForm

    template_name = "consultas/form.html"

    success_url = reverse_lazy("consultas_lista")

    def form_valid(self, form):

        form.instance.profissional = self.request.user

        resposta = super().form_valid(form)

        if "concluir" in self.request.POST:

            self.object.concluida = True
            self.object.save()

            self.object.agendamento.status = "CONCLUIDO"
            self.object.agendamento.save()

        return resposta

@user_passes_test(profissional)
def realizar_consulta(request, agendamento_id):

    agendamento = get_object_or_404(
        Agendamento,
        pk=agendamento_id
    )

    consulta, criada = Consulta.objects.get_or_create(

        agendamento=agendamento,

        defaults={
            "profissional": request.user
        }

    )

    return redirect(
        "consulta_editar",
        pk=consulta.pk
    )