from django import forms
from .models import Agendamento
from django.core.exceptions import ValidationError

class AgendamentoForm(forms.ModelForm):

    class Meta:
        model = Agendamento
        exclude = ["status"]

        widgets = {
            "data": forms.DateInput(attrs={"type": "date"}),
            "horario": forms.TimeInput(attrs={"type": "time"}),
        }

def clean(self):

    cleaned = super().clean()

    data = cleaned.get("data")

    horario = cleaned.get("horario")

    if self.instance.pk:

        existe = Agendamento.objects.filter(
            data=data,
            horario=horario
        ).exclude(pk=self.instance.pk)

    else:

        existe = Agendamento.objects.filter(
            data=data,
            horario=horario
        )

    if existe.exists():

        raise ValidationError(
            "Já existe um agendamento para esse horário."
        )

    return cleaned