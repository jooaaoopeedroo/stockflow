from django.contrib import messages
from django.db.models import ProtectedError, Q, Sum
from django.shortcuts import get_object_or_404, redirect, render

from .forms import CategoriaForm, ProdutoForm
from .models import Categoria, Produto


def inicio(request):
    """Exibe o painel geral do sistema."""

    # Calcula os totais que vão aparecer na página inicial
    contexto = {
        "total_produtos": Produto.objects.count(),
        "total_categorias": Categoria.objects.count(),
        "total_estoque": Produto.objects.aggregate(total=Sum("quantidade"))["total"]
        or 0,
    }

    # Envia as informações para a página inicial
    return render(request, "produtos/inicio.html", contexto)


def listar_produtos(request):
    """Lista os produtos e permite realizar buscas e filtros."""

    # Busca os produtos e organiza por ordem alfabética
    produtos = Produto.objects.select_related("categoria").order_by("nome")

    # Pega as informações digitadas na busca e no filtro
    busca = request.GET.get("busca", "").strip()
    categoria = request.GET.get("categoria", "")

    # Pesquisa pelo nome ou pela descrição do produto
    if busca:
        produtos = produtos.filter(
            Q(nome__icontains=busca) | Q(descricao__icontains=busca)
        )

    # Filtra os produtos pela categoria selecionada
    if categoria.isdecimal():
        produtos = produtos.filter(categoria_id=categoria)

    # Informações que serão enviadas para o HTML
    contexto = {
        "produtos": produtos,
        "categorias": Categoria.objects.order_by("nome"),
        "busca": busca,
        "categoria_selecionada": categoria,
    }

    return render(request, "produtos/listar_produtos.html", contexto)


def cadastrar_produto(request):
    """Cadastra um novo produto."""

    # Recebe os dados quando o usuário envia o formulário
    form = ProdutoForm(request.POST if request.method == "POST" else None)

    # Confere se os dados estão corretos antes de salvar
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Produto cadastrado com sucesso!")
        return redirect("listar_produtos")

    # Abre a tela de cadastro ou mostra os erros do formulário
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

    # Procura o produto pelo ID, caso não exista retorna erro 404
    produto = get_object_or_404(Produto, pk=pk)

    # Carrega o formulário com os dados do produto já cadastrado
    form = ProdutoForm(
        request.POST if request.method == "POST" else None,
        instance=produto,
    )

    # Salva as alterações feitas pelo usuário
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

    # Localiza o produto que será excluído
    produto = get_object_or_404(Produto, pk=pk)

    # Só exclui quando o usuário confirma a exclusão pelo formulário
    if request.method == "POST":
        produto.delete()
        messages.success(request, "Produto excluído com sucesso!")
        return redirect("listar_produtos")

    # Mostra a tela de confirmação antes de excluir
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

    # Organiza as categorias pelo nome
    categorias = Categoria.objects.order_by("nome")

    busca = request.GET.get("busca", "").strip()

    # Se tiver algo digitado na busca, filtra as categorias pelo nome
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

    # Formulário usado para cadastrar uma categoria
    form = CategoriaForm(request.POST if request.method == "POST" else None)

    # Verifica os dados antes de cadastrar no banco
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

    # Busca a categoria que o usuário quer editar
    categoria = get_object_or_404(Categoria, pk=pk)

    # Preenche o formulário com as informações atuais da categoria
    form = CategoriaForm(
        request.POST if request.method == "POST" else None,
        instance=categoria,
    )

    # Valida e salva as novas informações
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

    # Localiza a categoria pelo ID
    categoria = get_object_or_404(Categoria, pk=pk)

    if request.method == "POST":
        try:
            # Tenta excluir a categoria
            categoria.delete()
            messages.success(request, "Categoria excluída com sucesso!")

        except ProtectedError:
            # Não deixa excluir se ainda tiver produtos nessa categoria
            messages.error(
                request,
                "Não é possível excluir uma categoria que possui produtos vinculados.",
            )

        return redirect("listar_categorias")

    # Abre a página para confirmar a exclusão
    return render(
        request,
        "produtos/confirmar_exclusao.html",
        {
            "objeto": categoria,
            "titulo": "Excluir categoria",
            "voltar": "listar_categorias",
        },
    )
