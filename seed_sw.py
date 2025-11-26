from django.contrib.auth.models import User

from apps.aluno.models import Aluno
from apps.administrador.models import Administrador
from apps.materia.models import Materia
from apps.conteudo.models import Conteudo
from apps.questoes.models import QuestaoAlternativa, QuestaoDiscursiva

from django.db import transaction

print("\n=== Iniciando SEED (Engenharia de Software) ===")


with transaction.atomic():
    # 1) Super usuário / admin profile
    admin_user, created = User.objects.get_or_create(
        username="admin",
        defaults={"email": "admin@softwarecourse.local", "is_superuser": True, "is_staff": True}
    )
    if created:
        admin_user.set_password("admin123")
        admin_user.save()
        print("✔ Superusuário admin criado.")
    else:
        print("✔ Superusuário admin já existia.")

    admin_profile, _ = Administrador.objects.get_or_create(user=admin_user)
    print("✔ Perfil Administrador OK")

    # 2) Alunos (test)
    alunos_data = [
        ("aluno1", "aluno1@example.com", "Aluno Teste 1"),
        ("aluno2", "aluno2@example.com", "Aluno Teste 2"),
    ]
    alunos = []
    for username, email, nome in alunos_data:
        user, created = User.objects.get_or_create(
            username=username,
            defaults={"email": email}
        )
        if created:
            user.set_password("12345678")
            user.save()
        aluno_obj, _ = Aluno.objects.get_or_create(user=user, defaults={"nome": nome})
        alunos.append(aluno_obj)
    print("✔ Alunos criados:", [a.nome for a in alunos])

    # 3) Matérias (Engenharia de Software)
    materias_info = [
        ("Fundamentos de Engenharia de Software", "Visão geral, ciclo de vida, modelos de processo."),
        ("Engenharia de Requisitos", "Levantamento, especificação e validação de requisitos."),
        ("Modelagem e Arquitetura de Software", "Padrões, estilos arquiteturais e documentação."),
        ("Banco de Dados para Sistemas", "Modelagem relacional, SQL e integrações."),
        ("Testes e Qualidade de Software", "Tipos de testes, TDD, cobertura e automação."),
    ]
    materias = []
    for nome, descricao in materias_info:
        materia, _ = Materia.objects.update_or_create(
            nome=nome,
            defaults={"descricao": descricao, "administrador": admin_profile}
        )
        materias.append(materia)
    print("✔ Matérias criadas/atualizadas:", [m.nome for m in materias])

    # 4) Conteúdos (vinculados às matérias)
    conteudos_lista = [
        (materias[0], "Introdução ao Ciclo de Vida", "Modelos de processo: cascata, ágil, incremental."),
        (materias[0], "Gerenciamento de Configuração", "Controle de versões, branching e releases."),
        (materias[1], "Técnicas de Elicitação", "Entrevistas, workshops, user stories, casos de uso."),
        (materias[1], "Especificação de Requisitos", "Critérios de aceitação e requisitos não-funcionais."),
        (materias[2], "Padrões de Projeto", "Singleton, Factory, Observer, Strategy."),
        (materias[2], "Estilos Arquiteturais", "Monolito, Microserviços, Event-driven."),
        (materias[3], "Modelagem ER", "Entidades, relacionamentos, normalização."),
        (materias[3], "Consultas SQL Básicas", "SELECT, JOINs, GROUP BY e índices."),
        (materias[4], "Testes Unitários", "Exemplos com pytest / unittest e mocks."),
        (materias[4], "Integração Contínua", "Pipelines, cobertura, relatórios."),
    ]
    conteudos = []
    for materia, titulo, texto in conteudos_lista:
        c, _ = Conteudo.objects.update_or_create(
            titulo=titulo,
            materia=materia,
            defaults={"texto": texto, "administrador": admin_profile}
        )
        conteudos.append(c)
    print("✔ Conteúdos criados/atualizados:", [c.titulo for c in conteudos])

    # 5) Questões alternativas (exemplos)
    q_alt = [
        {
            "materia": materias[0],
            "enunciado": "Qual modelo é mais iterativo e incremental?",
            "opcoes": ["Cascata", "Modelo V", "Ágil", "Water-Scrum-Fall"],
            "correta": "Ágil"
        },
        {
            "materia": materias[3],
            "enunciado": "Qual comando é usado para juntar duas tabelas?",
            "opcoes": ["MERGE", "JOIN", "UNION", "CONNECT"],
            "correta": "JOIN"
        },
    ]
    for item in q_alt:
        QuestaoAlternativa.objects.update_or_create(
            materia=item["materia"],
            administrador=admin_profile,
            enunciado=item["enunciado"],
            nivel_dificuldade=1,
            tipo="alternativa",
            defaults={
        "alternativas": item["opcoes"],
        "resposta_correta": item["correta"]
    }
)
    print("✔ Questões alternativas criadas/atualizadas.")

    # 6) Questões discursivas
    q_disc = [
        {
            "materia": materias[1],
            "enunciado": "Explique diferença entre requisito funcional e não-funcional.",
            "resposta": "Funcionais definem comportamento; não-funcionais definem qualidades (performance, segurança)."
        },
        {
            "materia": materias[2],
            "enunciado": "O que é um padrão arquitetural?",
            "resposta": "Um conjunto de decisões recorrentes para organizar um sistema, com trade-offs conhecidos."
        },
    ]
    for item in q_disc:
        QuestaoDiscursiva.objects.update_or_create(
            enunciado=item["enunciado"],
            materia=item["materia"],
            defaults={
                "administrador": admin_profile,
                "nivel_dificuldade": 2,
                "tipo": "discursiva",
                "resposta_esperada": item["resposta"]
            }
        )
    print("✔ Questões discursivas criadas/atualizadas.")

    # 7) Marcar alguns conteúdos como concluídos (demo)
    if len(conteudos) >= 2 and len(alunos) >= 2:
        conteudos[0].alunos_concluintes.add(alunos[0])
        conteudos[2].alunos_concluintes.add(alunos[1])
        print("✔ Alguns conteúdos marcados como concluídos.")

print("\n=== SEED (Engenharia de Software) CONCLUÍDO ===\n")
