from django.db import models
from pacientes.models import Paciente

# Create your models here.

class Agendamento(models.Model):

    STATUS = [
        ("EM_ANDAMENTO", "Em andamento"),
        ("CONCLUIDO", "Concluído"),
        ("CANCELADO", "Cancelado"),
    ]

    paciente = models.ForeignKey(
        Paciente,
        on_delete=models.CASCADE,
        related_name="agendamentos"
    )

    data = models.DateField()

    horario = models.TimeField()

    observacoes = models.TextField(blank=True)

    status = models.CharField(
        max_length=20,
        choices=STATUS,
        default="EM_ANDAMENTO"
    )

    criado_em = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-data", "-horario"]
        unique_together = ("data", "horario")

    def __str__(self):
        return f"{self.paciente} - {self.data} {self.horario}"
    
