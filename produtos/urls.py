from django.urls import path

from . import views

urlpatterns = [
    # Rota da página inicial
    path("", views.inicio, name="inicio"),
    # Página que mostra todos os produtos cadastrados
    path("produtos/", views.listar_produtos, name="listar_produtos"),
    # Rota para cadastrar um novo produto
    path("produtos/novo/", views.cadastrar_produto, name="cadastrar_produto"),
    # Usa o ID do produto para saber qual será editado ou excluído
    path("produtos/<int:pk>/editar/", views.editar_produto, name="editar_produto"),
    path("produtos/<int:pk>/excluir/", views.excluir_produto, name="excluir_produto"),
    # Página que mostra as categorias cadastradas
    path("categorias/", views.listar_categorias, name="listar_categorias"),
    # Rota para cadastrar uma nova categoria
    path("categorias/nova/", views.cadastrar_categoria, name="cadastrar_categoria"),
    # Rotas de edição e exclusão das categorias pelo ID
    path(
        "categorias/<int:pk>/editar/", views.editar_categoria, name="editar_categoria"
    ),
    path(
        "categorias/<int:pk>/excluir/",
        views.excluir_categoria,
        name="excluir_categoria",
    ),
]
