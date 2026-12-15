from django.urls import path

from . import views

urlpatterns = [
    path("", views.inicio, name="inicio"),
    path("produtos/", views.listar_produtos, name="listar_produtos"),
    path("produtos/novo/", views.cadastrar_produto, name="cadastrar_produto"),
    path("produtos/<int:pk>/editar/", views.editar_produto, name="editar_produto"),
    path("produtos/<int:pk>/excluir/", views.excluir_produto, name="excluir_produto"),
    path("categorias/", views.listar_categorias, name="listar_categorias"),
    path("categorias/nova/", views.cadastrar_categoria, name="cadastrar_categoria"),
    path(
        "categorias/<int:pk>/editar/", views.editar_categoria, name="editar_categoria"
    ),
    path(
        "categorias/<int:pk>/excluir/",
        views.excluir_categoria,
        name="excluir_categoria",
    ),
]
