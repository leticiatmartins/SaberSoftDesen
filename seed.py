from django.contrib.auth.models import User

from apps.aluno.models import Aluno
from apps.administrador.models import Administrador
from apps.materia.models import Materia
from apps.conteudo.models import Conteudo
from apps.questoes.models import (
    QuestaoAlternativa,
    QuestaoDiscursiva
)


print("\n=== Iniciando SEED do banco ===")

# -------------------------------------------------------
# 1) Criar superusuário Admin (ou pegar se já existir)
# -------------------------------------------------------
admin_user, created = User.objects.get_or_create(
    username="admin",
    defaults={
        "email": "admin@sistema.com",
        "is_superuser": True,
        "is_staff": True,
    }
)
if created:
    admin_user.set_password("admin123")
    admin_user.save()
    print("✔ Superusuário ADMIN criado.")
else:
    print("✔ Superusuário ADMIN já existia.")

# Criar perfil Administrador (vinculado ao User)
admin_profile, created = Administrador.objects.get_or_create(user=admin_user)
print("✔ Perfil de Administrador OK.")

# -------------------------------------------------------
# 2) Criar alunos
# -------------------------------------------------------
alunos_data = [
    ("aluno1", "aluno1@gmail.com", "João da Silva"),
    ("aluno2", "aluno2@gmail.com", "Maria Oliveira"),
]

alunos = []

for username, email, nome in alunos_data:
    user, created = User.objects.get_or_create(
        username=username,
        defaults={
            "email": email,
            "password": "12345678",  # senha simples para teste
        }
    )
    if created:
        user.set_password("12345678")
        user.save()

    aluno_obj, _ = Aluno.objects.get_or_create(user=user, defaults={"nome": nome})
    alunos.append(aluno_obj)

print("✔ Alunos criados:", [a.nome for a in alunos])

# -------------------------------------------------------
# 3) Criar matérias
# -------------------------------------------------------
materias_info = [
    ("Matemática Básica", "Fundamentos de matemática para iniciantes"),
    ("Programação I", "Lógica e primeiros passos em Python"),
]

materias = []

for nome, descricao in materias_info:
    materia, _ = Materia.objects.get_or_create(
        nome=nome,
        defaults={
            "descricao": descricao,
            "administrador": admin_profile
        }
    )
    materias.append(materia)

print("✔ Matérias criadas:", [m.nome for m in materias])

# -------------------------------------------------------
# 4) Criar conteúdos para cada matéria
# -------------------------------------------------------
conteudos = []

conteudos_lista = [
    (materias[0], "Operações Básicas", "Soma, subtração, multiplicação e divisão."),
    (materias[0], "Frações", "Introdução a frações e números racionais."),
    (materias[1], "Introdução ao Python", "O que é Python? Primeiros comandos."),
    (materias[1], "Estruturas Condicionais", "If, elif, else."),
]

for materia, titulo, texto in conteudos_lista:
    c, _ = Conteudo.objects.get_or_create(
        titulo=titulo,
        materia=materia,
        defaults={"texto": texto}
    )
    conteudos.append(c)

print("✔ Conteúdos criados:", [c.titulo for c in conteudos])

# -------------------------------------------------------
# 5) Criar questões alternativas
# -------------------------------------------------------
questoes_alt = [
    {
        "materia": materias[0],
        "enunciado": "Quanto é 2 + 2?",
        "opcoes": ["1", "2", "3", "4"],
        "correta": "4"
    },
    {
        "materia": materias[1],
        "enunciado": "Qual destes é um tipo primitivo do Python?",
        "opcoes": ["string", "list", "dict", "bool"],
        "correta": "bool"
    },
]

for q in questoes_alt:
    QuestaoAlternativa.objects.get_or_create(
        materia=q["materia"],
        administrador=admin_profile,
        enunciado=q["enunciado"],
        nivel_dificuldade=1,
        tipo="alternativa",
        defaults={
            "alternativas": q["opcoes"],   # <-- campo correto
            "resposta_correta": q["correta"]
        }
    )

print("✔ Questões alternativas criadas.")


# -------------------------------------------------------
# 6) Criar questões discursivas
# -------------------------------------------------------
questoes_disc = [
    {
        "materia": materias[0],
        "enunciado": "Explique a diferença entre número inteiro e fracionário.",
        "resposta": "Números inteiros não possuem parte decimal, ao contrário dos fracionários."
    },
    {
        "materia": materias[1],
        "enunciado": "Explique o que é uma variável em programação.",
        "resposta": "Uma variável é um espaço de memória onde um valor é armazenado."
    },
]

for q in questoes_disc:
    QuestaoDiscursiva.objects.get_or_create(
        materia=q["materia"],
        administrador=admin_profile,
        enunciado=q["enunciado"],
        nivel_dificuldade=2,
        tipo="discursiva",
        defaults={"resposta_esperada": q["resposta"]}
    )

print("✔ Questões discursivas criadas.")

# -------------------------------------------------------
# 7) Marcar conteúdos como concluídos por alunos
# -------------------------------------------------------
conteudos[0].alunos_concluintes.add(alunos[0])
conteudos[2].alunos_concluintes.add(alunos[1])

print("✔ Conteúdos marcados como concluídos.")

print("\n=== SEED CONCLUÍDO COM SUCESSO ===\n")
