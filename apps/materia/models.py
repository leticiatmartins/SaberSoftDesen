from django.db import models

class Materia(models.Model):
    nome = models.CharField(max_length=100)
    descricao = models.TextField()

    administrador = models.ForeignKey(
        'administrador.Administrador',        # ← STRING!
        on_delete=models.SET_NULL,
        null=True,
        related_name='materias_gerenciadas'
    )

    def __str__(self):
        return self.nome
