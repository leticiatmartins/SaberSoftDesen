from django.db import models

class Conteudo(models.Model):
    titulo = models.CharField(max_length=200, default='Conteúdo Padrão')
    texto = models.TextField()

    materia = models.ForeignKey(
        'materia.Materia',          # ← STRING!
        on_delete=models.CASCADE,
        related_name='conteudos'
    )

    administrador = models.ForeignKey(
        'administrador.Administrador',   # ← STRING!
        on_delete=models.SET_NULL,
        null=True,
        related_name='conteudos_gerenciados'
    )

    alunos_concluintes = models.ManyToManyField(
        'aluno.Aluno',              # ← STRING!
        related_name='conteudos_concluidos',
        blank=True
    )

    def __str__(self):
        return f"{self.titulo} ({self.materia.nome})"
