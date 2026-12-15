from django.contrib import admin
from django.urls import include, path

# Rotas principais do projeto
urlpatterns = [
    # Permite acessar o painel administrativo do Django
    path("admin/", admin.site.urls),
    # Inclui todas as rotas que criamos no aplicativo de produtos
    path("", include("produtos.urls")),
]
