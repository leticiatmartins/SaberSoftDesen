from rest_framework import serializers
from django.contrib.auth.models import User
from .models import Aluno


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ["id", "email", "username", "password"]
        extra_kwargs = {
            "password": {"write_only": True},
            "username": {"read_only": True},  # 👈 não exigir no input
        }

    def create(self, validated_data):
        user = User.objects.create_user(
            username=validated_data["email"],  # 👈 seta automaticamente
            email=validated_data["email"],
            password=validated_data["password"],
        )
        return user


class AlunoSerializer(serializers.ModelSerializer):
    user = UserSerializer()

    class Meta:
        model = Aluno
        fields = "__all__"

    def create(self, validated_data):
        user_data = validated_data.pop("user")
        user = UserSerializer().create(user_data)
        aluno = Aluno.objects.create(user=user, **validated_data)
        return aluno
