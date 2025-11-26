from rest_framework import serializers
from django.contrib.auth.models import User

from .models import Aluno
from apps.administrador.models import Administrador


# MODELOS DE OUTROS APPS
from apps.materia.models import Materia
from apps.conteudo.models import Conteudo
from apps.questoes.models import (
    Questao,
    QuestaoAlternativa,
    QuestaoDiscursiva
)



# -----------------------------------------
# 1. USER SERIALIZER (cadastro)
# -----------------------------------------

class UserSerializer(serializers.ModelSerializer):
    nome = serializers.CharField(max_length=255, write_only=True)

    class Meta:
        model = User
        fields = ('id', 'email', 'username', 'password', 'nome')
        extra_kwargs = {'password': {'write_only': True}}

    def create(self, validated_data):
        nome = validated_data.pop("nome")

        user = User.objects.create_user(
            username=validated_data["username"],
            email=validated_data["email"],
            password=validated_data["password"]
        )

        # Criar aluno explicitamente
        Aluno.objects.create(
            user=user,
            nome=nome
        )

        return user


# -----------------------------------------
# 2. ALUNO SERIALIZER
# -----------------------------------------

class AlunoSerializer(serializers.ModelSerializer):
    user = UserSerializer(read_only=True)

    class Meta:
        model = Aluno
        fields = ('id', 'nome', 'user')


# -----------------------------------------
# 3. MATERIA SERIALIZER
# -----------------------------------------

class MateriaSerializer(serializers.ModelSerializer):
    administrador_nome = serializers.ReadOnlyField(source='administrador.user.username')

    class Meta:
        model = Materia
        fields = ('id', 'nome', 'descricao', 'administrador', 'administrador_nome')
        read_only_fields = ('administrador_nome', 'administrador')


# -----------------------------------------
# 4. CONTEÚDO SERIALIZER
# -----------------------------------------

class ConteudoSerializer(serializers.ModelSerializer):
    concluido_por = serializers.SerializerMethodField()

    class Meta:
        model = Conteudo
        fields = ('id', 'titulo', 'texto', 'materia', 'concluido_por')

    def get_concluido_por(self, obj):
        return obj.alunos_concluintes.count()


# -----------------------------------------
# 5. QUESTÃO ALTERNATIVA
# -----------------------------------------

class QuestaoAlternativaSerializer(serializers.ModelSerializer):
    class Meta:
        model = QuestaoAlternativa
        fields = (
            'id', 'enunciado', 'tipo', 'nivel_dificuldade',
            'materia', 'opcoes_resposta', 'resposta_correta'
        )
        read_only_fields = ('tipo', 'materia')


# -----------------------------------------
# 6. QUESTÃO DISCURSIVA
# -----------------------------------------

class QuestaoDiscursivaSerializer(serializers.ModelSerializer):
    class Meta:
        model = QuestaoDiscursiva
        fields = (
            'id', 'enunciado', 'tipo', 'nivel_dificuldade',
            'materia', 'resposta_esperada'
        )
        read_only_fields = ('tipo', 'materia')


# -----------------------------------------
# 7. LISTAGEM DE QUESTÕES (SEM DETALHE)
# -----------------------------------------

class QuestaoListSerializer(serializers.ModelSerializer):
    tipo_questao = serializers.SerializerMethodField()

    class Meta:
        model = Questao
        fields = ('id', 'enunciado', 'nivel_dificuldade', 'materia', 'tipo_questao')

    def get_tipo_questao(self, obj):
        if hasattr(obj, 'questaoalternativa'):
            return 'alternativa'
        if hasattr(obj, 'questaodiscursiva'):
            return 'discursiva'
        return 'base'
