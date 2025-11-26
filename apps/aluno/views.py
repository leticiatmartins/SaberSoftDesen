# apps/aluno/views.py
from rest_framework import generics, permissions, status, serializers
from rest_framework.response import Response
from rest_framework.views import APIView
from django.shortcuts import get_object_or_404

# MODELS
from .models import Aluno
from apps.administrador.models import Administrador
from apps.materia.models import Materia
from apps.conteudo.models import Conteudo
from apps.questoes.models import (
    Questao, QuestaoAlternativa, QuestaoDiscursiva
)

# SERIALIZERS
from .serializers import (
    AlunoSerializer, MateriaSerializer, UserSerializer,
    QuestaoAlternativaSerializer, QuestaoDiscursivaSerializer,
    QuestaoListSerializer, ConteudoSerializer
)


#
# 1. VIEW PARA CADASTRO DE ALUNO
#
class AlunoCadastroView(generics.CreateAPIView):
    serializer_class = UserSerializer
    permission_classes = [permissions.AllowAny]

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.save()
        
        aluno = Aluno.objects.get(user=user)
        aluno_serializer = AlunoSerializer(aluno)

        return Response(
            {
                'status': 'success',
                'message': 'Aluno e Usuário criados com sucesso.',
                'aluno': aluno_serializer.data,
            },
            status=status.HTTP_201_CREATED
        )

#
# 2. LISTAR E CRIAR MATÉRIAS
#
class MateriaListCreateView(generics.ListCreateAPIView):
    queryset = Materia.objects.all()
    serializer_class = MateriaSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

    def perform_create(self, serializer):
        try:
            administrador_instance = Administrador.objects.get(user=self.request.user)
            serializer.save(administrador=administrador_instance)
        except Administrador.DoesNotExist:
            raise PermissionError("Apenas Administradores podem criar Matérias.")

#
# 3 — QUESTÕES
#

class QuestaoListView(generics.ListAPIView):
    queryset = Questao.objects.all()
    serializer_class = QuestaoListSerializer
    permission_classes = [permissions.AllowAny]

    def get_queryset(self):
        queryset = super().get_queryset()
        materia_id = self.request.query_params.get('materia_id')
        if materia_id:
            queryset = queryset.filter(materia_id=materia_id)
        return queryset


def perform_questao_create(request, serializer):
    materia_id = request.data.get('materia')
    if not materia_id:
        raise serializers.ValidationError({"materia": "O ID da Matéria é obrigatório."})

    try:
        materia = Materia.objects.get(pk=materia_id)
    except Materia.DoesNotExist:
        raise serializers.ValidationError({"materia": "Matéria não encontrada."})

    try:
        administrador_instance = Administrador.objects.get(user=request.user)
    except Administrador.DoesNotExist:
        raise serializers.ValidationError({"detail": "Apenas Administradores podem criar Questões."})

    serializer.save(
        materia=materia,
        administrador=administrador_instance,
        tipo=serializer.Meta.model.__name__,
    )


class QuestaoAlternativaCreateView(generics.CreateAPIView):
    queryset = QuestaoAlternativa.objects.all()
    serializer_class = QuestaoAlternativaSerializer
    permission_classes = [permissions.IsAuthenticated]

    def perform_create(self, serializer):
        perform_questao_create(self.request, serializer)


class QuestaoDiscursivaCreateView(generics.CreateAPIView):
    queryset = QuestaoDiscursiva.objects.all()
    serializer_class = QuestaoDiscursivaSerializer
    permission_classes = [permissions.IsAuthenticated]

    def perform_create(self, serializer):
        perform_questao_create(self.request, serializer)

#
# 4 — CONTEÚDOS
#

class ConteudoListCreateView(generics.ListCreateAPIView):
    queryset = Conteudo.objects.all()
    serializer_class = ConteudoSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

    def perform_create(self, serializer):
        materia_id = self.request.data.get('materia')
        if not materia_id:
            raise serializers.ValidationError({"materia": "O ID da Matéria é obrigatório."})

        try:
            administrador_instance = Administrador.objects.get(user=self.request.user)
            materia = Materia.objects.get(pk=materia_id)
        except Administrador.DoesNotExist:
            raise serializers.ValidationError({"detail": "Apenas Administradores podem criar Conteúdo."})
        except Materia.DoesNotExist:
            raise serializers.ValidationError({"materia": "Matéria não encontrada."})

        serializer.save(
            administrador=administrador_instance,
            materia=materia
        )


class ConteudoDetailUpdateDestroyView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Conteudo.objects.all()
    serializer_class = ConteudoSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]


class MarcarConteudoConcluidoView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request, pk):
        conteudo = get_object_or_404(Conteudo, pk=pk)

        try:
            aluno = Aluno.objects.get(user=request.user)
        except Aluno.DoesNotExist:
            return Response(
                {"detail": "Apenas perfis de Aluno podem marcar conteúdos como concluídos."},
                status=status.HTTP_403_FORBIDDEN
            )

        conteudo.alunos_concluintes.add(aluno)

        return Response(
            {
                "status": "success",
                "message": f"Conteúdo {pk} marcado como concluído pelo aluno {aluno.nome}."
            },
            status=status.HTTP_200_OK
        )
