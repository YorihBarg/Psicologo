from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from django.contrib.auth.decorators import user_passes_test
from django.utils.decorators import method_decorator
from config.core.permissoes import secretaria_ou_profissional
from .models import Paciente
from .forms import PacienteForm
# Create your views here.

@method_decorator(
    user_passes_test(secretaria_ou_profissional),
    name="dispatch"
)
class PacienteListView(ListView):
    model = Paciente
    template_name = "pacientes/lista.html"
    context_object_name = "pacientes"

@method_decorator(
    user_passes_test(secretaria_ou_profissional),
    name="dispatch"
)
class PacienteCreateView(CreateView):
    model = Paciente
    form_class = PacienteForm
    template_name = "pacientes/form.html"
    success_url = reverse_lazy("pacientes_lista")

@method_decorator(
    user_passes_test(secretaria_ou_profissional),
    name="dispatch"
)
class PacienteUpdateView(UpdateView):
    model = Paciente
    form_class = PacienteForm
    template_name = "pacientes/form.html"
    success_url = reverse_lazy("pacientes_lista")

@method_decorator(
    user_passes_test(secretaria_ou_profissional),
    name="dispatch"
)
class PacienteDeleteView(DeleteView):
    model = Paciente
    template_name = "pacientes/excluir.html"
    success_url = reverse_lazy("pacientes_lista")