from django.contrib import admin

from apps.aluno.models import Aluno
from apps.administrador.models import Administrador
from apps.materia.models import Materia
from apps.conteudo.models import Conteudo
from apps.questoes.models import Questao, QuestaoAlternativa, QuestaoDiscursiva


admin.site.register(Aluno)
admin.site.register(Administrador)
admin.site.register(Materia)
admin.site.register(Conteudo)


class QuestaoAdmin(admin.ModelAdmin):
    list_display = ('id', 'tipo', 'materia', 'nivel_dificuldade', 'administrador')
    list_filter = ('materia', 'nivel_dificuldade', 'tipo')


admin.site.register(Questao, QuestaoAdmin)
admin.site.register(QuestaoAlternativa)
admin.site.register(QuestaoDiscursiva)
