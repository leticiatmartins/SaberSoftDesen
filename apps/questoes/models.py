# apps/questoes/models.py

from django.db import models

# IMPORTAÇÕES CORRETAS — sem loops circulares
from apps.materia.models import Materia
from apps.administrador.models import Administrador


# -----------------------------
# MODELO BASE: Questao
# -----------------------------
class Questao(models.Model):
    titulo = models.CharField(max_length=255)
    enunciado = models.TextField()

    materia = models.ForeignKey(
        Materia,
        on_delete=models.CASCADE,
        related_name='questoes'
    )

    administrador = models.ForeignKey(
        Administrador,
        on_delete=models.CASCADE,
        related_name='questoes_criadas'
    )

    tipo = models.CharField(max_length=50)
    nivel_dificuldade = models.IntegerField(default=1)

    class Meta:
        verbose_name = "Questão"
        verbose_name_plural = "Questões"

    def __str__(self):
        return f"{self.titulo} ({self.materia.nome})"


# -----------------------------
# QUESTÃO DE ALTERNATIVA
# -----------------------------
class QuestaoAlternativa(Questao):
    alternativas = models.JSONField()
    resposta_correta = models.CharField(max_length=255)

    class Meta:
        verbose_name = "Questão de Alternativa"
        verbose_name_plural = "Questões de Alternativa"


# -----------------------------
# QUESTÃO DISCURSIVA
# -----------------------------
class QuestaoDiscursiva(Questao):
    resposta_esperada = models.TextField()

    class Meta:
        verbose_name = "Questão Discursiva"
        verbose_name_plural = "Questões Discursivas"
