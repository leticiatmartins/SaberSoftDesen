from django.shortcuts import render

# Create your views here.
from rest_framework import generics
from rest_framework.permissions import AllowAny
from .serializers import AlunoSerializer
from .models import Aluno
from .serializers import AlunoSerializer

# View que lida com a criação (POST) de um novo aluno
class CadastroAlunoView(generics.CreateAPIView):
    queryset = Aluno.objects.all()
    serializer_class = AlunoSerializer
    # Permite que qualquer pessoa (não autenticada) acesse o cadastro
    permission_classes = [AllowAny] 

class ListaAlunosView(generics.ListAPIView):
    queryset = Aluno.objects.all()
    serializer_class = AlunoSerializer
    # Definimos que apenas usuários logados (autenticados) podem listar.
    # No momento, vamos usar AllowAny para simplificar o teste.
    permission_classes = [AllowAny] # Mude para [IsAuthenticated] em um projeto real! 
