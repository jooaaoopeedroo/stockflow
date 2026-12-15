from django.contrib import messages
from django.db.models import ProtectedError, Q, Sum
from django.shortcuts import get_object_or_404, redirect, render

from .forms import CategoriaForm, ProdutoForm
from .models import Categoria, Produto


def inicio(request):
    """Exibe o painel geral do sistema."""

    contexto = {
        "total_produtos": Produto.objects.count(),
        "total_categorias": Categoria.objects.count(),
        "total_estoque": Produto.objects.aggregate(total=Sum("quantidade"))["total"]
        or 0,
    }

    return render(request, "produtos/inicio.html", contexto)


def listar_produtos(request):
    """Lista os produtos e permite realizar buscas e filtros."""

    produtos = Produto.objects.select_related("categoria").order_by("nome")

    busca = request.GET.get("busca", "").strip()
    categoria = request.GET.get("categoria", "")

    if busca:
        produtos = produtos.filter(
            Q(nome__icontains=busca) | Q(descricao__icontains=busca)
        )

    if categoria.isdecimal():
        produtos = produtos.filter(categoria_id=categoria)

    contexto = {
        "produtos": produtos,
        "categorias": Categoria.objects.order_by("nome"),
        "busca": busca,
        "categoria_selecionada": categoria,
    }

    return render(request, "produtos/listar_produtos.html", contexto)


def cadastrar_produto(request):
    """Cadastra um novo produto."""

    form = ProdutoForm(request.POST if request.method == "POST" else None)

    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Produto cadastrado com sucesso!")
        return redirect("listar_produtos")

    return render(
        request,
        "produtos/formulario.html",
        {
            "form": form,
            "titulo": "Cadastrar produto",
            "voltar": "listar_produtos",
        },
    )


def editar_produto(request, pk):
    """Edita um produto existente."""

    produto = get_object_or_404(Produto, pk=pk)

    form = ProdutoForm(
        request.POST if request.method == "POST" else None,
        instance=produto,
    )

    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Produto atualizado com sucesso!")
        return redirect("listar_produtos")

    return render(
        request,
        "produtos/formulario.html",
        {
            "form": form,
            "titulo": "Editar produto",
            "voltar": "listar_produtos",
        },
    )


def excluir_produto(request, pk):
    """Exclui um produto após confirmação."""

    produto = get_object_or_404(Produto, pk=pk)

    if request.method == "POST":
        produto.delete()
        messages.success(request, "Produto excluído com sucesso!")
        return redirect("listar_produtos")

    return render(
        request,
        "produtos/confirmar_exclusao.html",
        {
            "objeto": produto,
            "titulo": "Excluir produto",
            "voltar": "listar_produtos",
        },
    )


def listar_categorias(request):
    """Lista todas as categorias cadastradas."""

    categorias = Categoria.objects.order_by("nome")

    busca = request.GET.get("busca", "").strip()

    if busca:
        categorias = categorias.filter(nome__icontains=busca)

    return render(
        request,
        "produtos/listar_categorias.html",
        {
            "categorias": categorias,
            "busca": busca,
        },
    )


def cadastrar_categoria(request):
    """Cadastra uma nova categoria."""

    form = CategoriaForm(request.POST if request.method == "POST" else None)

    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Categoria cadastrada com sucesso!")
        return redirect("listar_categorias")

    return render(
        request,
        "produtos/formulario.html",
        {
            "form": form,
            "titulo": "Cadastrar categoria",
            "voltar": "listar_categorias",
        },
    )


def editar_categoria(request, pk):
    """Edita uma categoria existente."""

    categoria = get_object_or_404(Categoria, pk=pk)

    form = CategoriaForm(
        request.POST if request.method == "POST" else None,
        instance=categoria,
    )

    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Categoria atualizada com sucesso!")
        return redirect("listar_categorias")

    return render(
        request,
        "produtos/formulario.html",
        {
            "form": form,
            "titulo": "Editar categoria",
            "voltar": "listar_categorias",
        },
    )


def excluir_categoria(request, pk):
    """Exclui uma categoria sem produtos vinculados."""

    categoria = get_object_or_404(Categoria, pk=pk)

    if request.method == "POST":
        try:
            categoria.delete()
            messages.success(request, "Categoria excluída com sucesso!")
        except ProtectedError:
            messages.error(
                request,
                "Não é possível excluir uma categoria que possui produtos vinculados.",
            )

        return redirect("listar_categorias")

    return render(
        request,
        "produtos/confirmar_exclusao.html",
        {
            "objeto": categoria,
            "titulo": "Excluir categoria",
            "voltar": "listar_categorias",
        },
    )
