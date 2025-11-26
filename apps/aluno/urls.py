# aluno/urls.py

from django.urls import path
from .views import (
    # Views de Perfil/Autenticação
    AlunoCadastroView,  # Corrigido o nome da View de Cadastro
    # Materia
    MateriaListCreateView,
    # Conteudo
    ConteudoListCreateView,
    ConteudoDetailUpdateDestroyView,
    MarcarConteudoConcluidoView,
    # Questao
    QuestaoListView,
    QuestaoAlternativaCreateView,
    QuestaoDiscursivaCreateView,
)

# Nota: As Views antigas 'ListaAlunosView' não foram implementadas, 
# mas usei 'AlunoCadastroView' que você implementou.

urlpatterns = [
    # 📌 ROTAS DE PERFIL / AUTENTICAÇÃO (ALUNO)
    path('aluno/cadastro/', AlunoCadastroView.as_view(), name='aluno-cadastro'),
    
    # 📌 ROTAS DE MATÉRIA
    path('materia/', MateriaListCreateView.as_view(), name='materia-list-create'),
    
    # 📌 ROTAS DE CONTEÚDO
    path('conteudo/', ConteudoListCreateView.as_view(), name='conteudo-list-create'),
    path('conteudo/<int:pk>/', ConteudoDetailUpdateDestroyView.as_view(), name='conteudo-detail-update-destroy'),
    # 📌 ROTA DE CONCLUSÃO DE CONTEÚDO (NOVA)
    path('conteudo/<int:pk>/concluir/', MarcarConteudoConcluidoView.as_view(), name='conteudo-marcar-concluido'),
    
    # 📌 ROTAS DE QUESTÃO
    path('questao/', QuestaoListView.as_view(), name='questao-list'),
    path('questao/alternativa/', QuestaoAlternativaCreateView.as_view(), name='questao-alternativa-create'),
    path('questao/discursiva/', QuestaoDiscursivaCreateView.as_view(), name='questao-discursiva-create'),
]