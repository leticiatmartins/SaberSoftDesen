# aluno/urls.py
from django.urls import path
from .views import CadastroAlunoView, ListaAlunosView

urlpatterns = [
    path('cadastro/', CadastroAlunoView.as_view(), name='aluno-cadastro'),
    path('', ListaAlunosView.as_view(), name='aluno-lista'),

]

