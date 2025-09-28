# aluno/models.py
from django.db import models
from django.contrib.auth.models import User # Usaremos o User padrão do Django para login

class Aluno(models.Model):
    # Atributos: - id, - nome, - email, - senha, - progresso
    
    # Herda os campos de autenticação do Django (username, email, senha)
    # Recomendação de Segurança: Usar um User do Django para gerenciar login/senha
    user = models.OneToOneField(User, on_delete=models.CASCADE, primary_key=True)
    
    # Atributos adicionais do Aluno
    nome_completo = models.CharField(max_length=255, null=False, blank=False) 
    
    # O atributo 'progresso' será armazenado em um modelo separado,
    # mas para simplificar agora, vamos mantê-lo simples ou como JSONField (se usar uma versão mais recente do Django e um banco compatível)
    # Por enquanto, focaremos apenas no que é necessário para o Cadastro de Aluno
    
    # Campos de controle (Bons para todo modelo)
    data_criacao = models.DateTimeField(auto_now_add=True)
    data_atualizacao = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.nome_completo

    # Operação de visualizar (não é necessária como método aqui, mas é implicitamente disponível)
    # def get_progresso(self):
    #     # Lógica para calcular/retornar o progresso
    #     pass
    
# Importante: Registre o app 'aluno' no seu settings.py!