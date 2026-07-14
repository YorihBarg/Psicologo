from django.db import models
from django.contrib.auth.models import User
from agendamentos.models import Agendamento

# Create your models here.

class Consulta(models.Model):

    agendamento = models.OneToOneField(
        Agendamento,
        on_delete=models.CASCADE
    )

    anotacoes = models.TextField(blank=True)

    pontos_atencao = models.TextField(blank=True)

    profissional = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    data_atendimento = models.DateTimeField(auto_now_add=True)

    concluida = models.BooleanField(default=False)

    def __str__(self):
        return f"Consulta - {self.agendamento}"