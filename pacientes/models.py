from django.db import models

# Create your models here.

class Paciente(models.Model):

    cpf = models.CharField("CPF", max_length=11, unique=True)

    nome = models.CharField("Nome", max_length=100)

    sobrenome = models.CharField("Sobrenome", max_length=100)

    data_nascimento = models.DateField("Data de nascimento")

    cep = models.CharField(max_length=8)

    logradouro = models.CharField(max_length=100)

    numero = models.CharField(max_length=10)

    bairro = models.CharField(max_length=100)

    estado = models.CharField(max_length=2)

    cidade = models.CharField(max_length=100)

    utilizar_mesmo_endereco = models.BooleanField(default=True)

    cep_cobranca = models.CharField(max_length=8, blank=True)

    logradouro_cobranca = models.CharField(max_length=100, blank=True)

    numero_cobranca = models.CharField(max_length=10, blank=True)

    bairro_cobranca = models.CharField(max_length=100, blank=True)

    estado_cobranca = models.CharField(max_length=2, blank=True)

    cidade_cobranca = models.CharField(max_length=100, blank=True)

    telefone = models.CharField(max_length=20)

    whatsapp = models.CharField(max_length=20)

    email = models.EmailField()

    class Meta:
        ordering = ['nome', 'sobrenome']

    def __str__(self):
        return f"{self.nome} {self.sobrenome}"