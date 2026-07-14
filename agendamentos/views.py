from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from .models import Agendamento
from .forms import AgendamentoForm
from django.contrib.auth.decorators import user_passes_test
from django.utils.decorators import method_decorator
from config.core.permissoes import secretaria_ou_profissional
# Create your views here.

@method_decorator(
    user_passes_test(secretaria_ou_profissional),
    name="dispatch"
)
class AgendamentoListView(ListView):

    model = Agendamento

    template_name = "agendamentos/lista.html"

    context_object_name = "agendamentos"

@method_decorator(
    user_passes_test(secretaria_ou_profissional),
    name="dispatch"
)
class AgendamentoCreateView(CreateView):

    model = Agendamento

    form_class = AgendamentoForm

    template_name = "agendamentos/form.html"

    success_url = reverse_lazy("agendamentos_lista")

    def form_valid(self, form):
        form.instance.status = "EM_ANDAMENTO"
        return super().form_valid(form)
    

@method_decorator(
    user_passes_test(secretaria_ou_profissional),
    name="dispatch"
)
class AgendamentoUpdateView(UpdateView):

    model = Agendamento

    form_class = AgendamentoForm

    template_name = "agendamentos/form.html"

    success_url = reverse_lazy("agendamentos_lista")

@method_decorator(
    user_passes_test(secretaria_ou_profissional),
    name="dispatch"
)
class AgendamentoDeleteView(DeleteView):

    model = Agendamento

    template_name = "agendamentos/excluir.html"

    success_url = reverse_lazy("agendamentos_lista")