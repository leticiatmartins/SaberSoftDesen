# aluno/tests.py
from rest_framework.test import APITestCase
from rest_framework import status
from django.urls import reverse
from aluno.models import Aluno
import unittest

class AlunoAPITest(APITestCase):
    # A URL para a rota de cadastro que definimos
    CADASTRO_URL = reverse('aluno:aluno-cadastro')
    
    # URL para a rota de listagem
    LISTA_URL = reverse('aluno:aluno-lista')

    def setUp(self):
        # Dados de teste para o cadastro
        self.payload = {
            'nome_completo': 'Teste Funcional',
            'user': {
                'email': 'teste.funcional@unb.br',
                'password': 'SenhaCorreta123!'
            }
        }
        
    # --- 1. Teste de Criação (CREATE - História de Usuário) ---
    def test_cadastro_aluno_sucesso(self):
        """
        Garante que um novo aluno pode ser cadastrado via POST.
        Comprova a implementação da História de Usuário.
        """
        response = self.client.post(self.CADASTRO_URL, self.payload, format='json')
        
        # O status code esperado para uma criação bem-sucedida é 201 Created
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        # Verifica se o aluno foi criado no banco
        self.assertEqual(Aluno.objects.count(), 1) 
        # Verifica se o email retornado está correto
        self.assertEqual(response.data['user']['email'], self.payload['user']['email'])
        
    # --- 2. Teste de Listagem (READ) ---
    def test_listar_alunos(self):
        """
        Garante que a lista de alunos pode ser acessada via GET.
        """
        # Primeiro, cadastra um aluno para ter o que listar
        self.client.post(self.CADASTRO_URL, self.payload, format='json')
        
        # Faz a requisição GET para listar
        response = self.client.get(self.LISTA_URL)
        
        # O status code esperado para uma listagem bem-sucedida é 200 OK
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        # Verifica se a lista retornada tem 1 item
        self.assertEqual(len(response.data), 1)

    @unittest.skip("Funcionalidade de Login/Autenticação (WIP) será implementada na próxima fase.")
    def test_autenticacao_login_skipado(self):
        # Se este teste fosse executado, ele testaria o login. 
        # Mas ele será ignorado por causa do decorator @unittest.skip.
        self.fail("Este teste não deve ser executado, apenas pulado (skipped).")