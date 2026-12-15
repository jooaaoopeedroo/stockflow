from decimal import Decimal

from django.core.exceptions import ValidationError
from django.db.models import ProtectedError
from django.test import TestCase
from django.urls import reverse

from .models import Categoria, Produto


class StockFlowTests(TestCase):
    """Testes automatizados dos models e views do StockFlow."""

    def setUp(self):
        """Cria registros para serem utilizados nos testes."""

        # Cria uma categoria de exemplo para os testes
        self.categoria = Categoria.objects.create(
            nome="Eletrônicos", descricao="Produtos eletrônicos"
        )

        # Cria um produto e vincula ele à categoria
        self.produto = Produto.objects.create(
            nome="Mouse",
            descricao="Mouse sem fio",
            preco=Decimal("59.90"),
            quantidade=10,
            categoria=self.categoria,
        )

    def test_categoria_str(self):
        """Verifica a representação textual da categoria."""

        # Confere se retorna o nome correto da categoria
        self.assertEqual(str(self.categoria), "Eletrônicos")

    def test_produto_str(self):
        """Verifica a representação textual do produto."""

        self.assertEqual(str(self.produto), "Mouse")

    def test_relacionamento(self):
        """Verifica o relacionamento entre produto e categoria."""

        # Confere se o produto está vinculado à categoria certa
        self.assertEqual(self.produto.categoria, self.categoria)
        self.assertEqual(self.categoria.produtos.count(), 1)

    def test_preco_negativo(self):
        """Verifica se preços negativos são rejeitados."""

        # Coloca um preço inválido para testar a validação
        self.produto.preco = Decimal("-10.00")

        with self.assertRaises(ValidationError):
            self.produto.full_clean()

    def test_quantidade_negativa(self):
        """Verifica se quantidades negativas são rejeitadas."""

        # O sistema não deve aceitar quantidade negativa
        self.produto.quantidade = -5

        with self.assertRaises(ValidationError):
            self.produto.full_clean()

    def test_proteger_categoria(self):
        """Impede excluir categorias com produtos vinculados."""

        # A exclusão deve ser bloqueada pois a categoria tem um produto
        with self.assertRaises(ProtectedError):
            self.categoria.delete()

    def test_pagina_inicial(self):
        """Verifica se a página inicial funciona."""

        resposta = self.client.get(reverse("inicio"))

        # O código 200 indica que a página abriu corretamente
        self.assertEqual(resposta.status_code, 200)
        self.assertTemplateUsed(resposta, "produtos/inicio.html")

    def test_listagem_produtos(self):
        """Verifica a exibição dos produtos cadastrados."""

        resposta = self.client.get(reverse("listar_produtos"))

        # Confere se o produto aparece na listagem
        self.assertEqual(resposta.status_code, 200)
        self.assertContains(resposta, "Mouse")

    def test_cadastrar_categoria(self):
        """Verifica o cadastro de uma nova categoria."""

        # Simula o envio do formulário de cadastro
        resposta = self.client.post(
            reverse("cadastrar_categoria"),
            {
                "nome": "Papelaria",
                "descricao": "Materiais de escritório",
            },
        )

        # Confere se a categoria foi salva no banco de dados
        self.assertRedirects(resposta, reverse("listar_categorias"))
        self.assertTrue(Categoria.objects.filter(nome="Papelaria").exists())

    def test_cadastrar_produto(self):
        """Verifica o cadastro de um novo produto."""

        # Simula o cadastro de outro produto no estoque
        resposta = self.client.post(
            reverse("cadastrar_produto"),
            {
                "nome": "Teclado",
                "descricao": "Teclado USB",
                "preco": "89.90",
                "quantidade": 5,
                "categoria": self.categoria.pk,
            },
        )

        # Verifica se voltou para a listagem e se o produto existe
        self.assertRedirects(resposta, reverse("listar_produtos"))
        self.assertTrue(Produto.objects.filter(nome="Teclado").exists())

    def test_editar_produto(self):
        """Verifica a edição de um produto existente."""

        # Envia novas informações para um produto já cadastrado
        resposta = self.client.post(
            reverse("editar_produto", args=[self.produto.pk]),
            {
                "nome": "Mouse Gamer",
                "descricao": "Mouse atualizado",
                "preco": "79.90",
                "quantidade": 15,
                "categoria": self.categoria.pk,
            },
        )

        # Busca novamente os dados do produto no banco
        self.produto.refresh_from_db()

        # Confere se as alterações foram salvas
        self.assertRedirects(resposta, reverse("listar_produtos"))
        self.assertEqual(self.produto.nome, "Mouse Gamer")
        self.assertEqual(self.produto.quantidade, 15)

    def test_excluir_produto(self):
        """Verifica a exclusão de um produto."""

        resposta = self.client.post(reverse("excluir_produto", args=[self.produto.pk]))

        # Depois da exclusão o produto não deve mais existir
        self.assertRedirects(resposta, reverse("listar_produtos"))
        self.assertFalse(Produto.objects.filter(pk=self.produto.pk).exists())

    def test_busca_produto(self):
        """Verifica o funcionamento da busca por nome."""

        # Simula uma pesquisa pela palavra Mouse
        resposta = self.client.get(reverse("listar_produtos"), {"busca": "Mouse"})

        self.assertEqual(resposta.status_code, 200)
        self.assertContains(resposta, "Mouse")

    def test_produto_inexistente(self):
        """Verifica o tratamento de registros inexistentes."""

        # Tenta acessar um produto com um ID que não existe
        resposta = self.client.get(reverse("editar_produto", args=[99999]))

        # O sistema deve retornar o erro 404
        self.assertEqual(resposta.status_code, 404)

    def test_exclusao_categoria_protegida(self):
        """Verifica o tratamento da exclusão bloqueada."""

        # Tenta excluir uma categoria que ainda tem produtos
        resposta = self.client.post(
            reverse("excluir_categoria", args=[self.categoria.pk]), follow=True
        )

        # Confere se a categoria continua no banco e se aparece o aviso
        self.assertEqual(resposta.status_code, 200)
        self.assertTrue(Categoria.objects.filter(pk=self.categoria.pk).exists())
        self.assertContains(resposta, "Não é possível excluir")

    def test_editar_categoria(self):
        """Verifica a edição de uma categoria."""

        # Altera o nome e a descrição da categoria
        resposta = self.client.post(
            reverse("editar_categoria", args=[self.categoria.pk]),
            {
                "nome": "Informática",
                "descricao": "Produtos de informática",
            },
        )

        self.categoria.refresh_from_db()

        # Confere se o novo nome foi salvo
        self.assertRedirects(resposta, reverse("listar_categorias"))
        self.assertEqual(self.categoria.nome, "Informática")

    def test_excluir_categoria(self):
        """Verifica a exclusão de categoria sem produtos."""

        # Cria uma categoria sem nenhum produto vinculado
        categoria = Categoria.objects.create(nome="Móveis")

        resposta = self.client.post(reverse("excluir_categoria", args=[categoria.pk]))

        # Nesse caso a exclusão deve funcionar normalmente
        self.assertRedirects(resposta, reverse("listar_categorias"))
        self.assertFalse(Categoria.objects.filter(pk=categoria.pk).exists())
