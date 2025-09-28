# plataforma_estudos/urls.py (Principal)
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    # Inclui as rotas do seu novo app de aluno na API
    path('api/v1/aluno/', include(('aluno.urls', 'aluno'), namespace='aluno')),
    
]