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

        self.categoria = Categoria.objects.create(
            nome="Eletrônicos", descricao="Produtos eletrônicos"
        )

        self.produto = Produto.objects.create(
            nome="Mouse",
            descricao="Mouse sem fio",
            preco=Decimal("59.90"),
            quantidade=10,
            categoria=self.categoria,
        )

    def test_categoria_str(self):
        """Verifica a representação textual da categoria."""

        self.assertEqual(str(self.categoria), "Eletrônicos")

    def test_produto_str(self):
        """Verifica a representação textual do produto."""

        self.assertEqual(str(self.produto), "Mouse")

    def test_relacionamento(self):
        """Verifica o relacionamento entre produto e categoria."""

        self.assertEqual(self.produto.categoria, self.categoria)
        self.assertEqual(self.categoria.produtos.count(), 1)

    def test_preco_negativo(self):
        """Verifica se preços negativos são rejeitados."""

        self.produto.preco = Decimal("-10.00")

        with self.assertRaises(ValidationError):
            self.produto.full_clean()

    def test_quantidade_negativa(self):
        """Verifica se quantidades negativas são rejeitadas."""

        self.produto.quantidade = -5

        with self.assertRaises(ValidationError):
            self.produto.full_clean()

    def test_proteger_categoria(self):
        """Impede excluir categorias com produtos vinculados."""

        with self.assertRaises(ProtectedError):
            self.categoria.delete()

    def test_pagina_inicial(self):
        """Verifica se a página inicial funciona."""

        resposta = self.client.get(reverse("inicio"))

        self.assertEqual(resposta.status_code, 200)
        self.assertTemplateUsed(resposta, "produtos/inicio.html")

    def test_listagem_produtos(self):
        """Verifica a exibição dos produtos cadastrados."""

        resposta = self.client.get(reverse("listar_produtos"))

        self.assertEqual(resposta.status_code, 200)
        self.assertContains(resposta, "Mouse")

    def test_cadastrar_categoria(self):
        """Verifica o cadastro de uma nova categoria."""

        resposta = self.client.post(
            reverse("cadastrar_categoria"),
            {
                "nome": "Papelaria",
                "descricao": "Materiais de escritório",
            },
        )

        self.assertRedirects(resposta, reverse("listar_categorias"))
        self.assertTrue(Categoria.objects.filter(nome="Papelaria").exists())

    def test_cadastrar_produto(self):
        """Verifica o cadastro de um novo produto."""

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

        self.assertRedirects(resposta, reverse("listar_produtos"))
        self.assertTrue(Produto.objects.filter(nome="Teclado").exists())

    def test_editar_produto(self):
        """Verifica a edição de um produto existente."""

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

        self.produto.refresh_from_db()

        self.assertRedirects(resposta, reverse("listar_produtos"))
        self.assertEqual(self.produto.nome, "Mouse Gamer")
        self.assertEqual(self.produto.quantidade, 15)

    def test_excluir_produto(self):
        """Verifica a exclusão de um produto."""

        resposta = self.client.post(reverse("excluir_produto", args=[self.produto.pk]))

        self.assertRedirects(resposta, reverse("listar_produtos"))
        self.assertFalse(Produto.objects.filter(pk=self.produto.pk).exists())

    def test_busca_produto(self):
        """Verifica o funcionamento da busca por nome."""

        resposta = self.client.get(reverse("listar_produtos"), {"busca": "Mouse"})

        self.assertEqual(resposta.status_code, 200)
        self.assertContains(resposta, "Mouse")

    def test_produto_inexistente(self):
        """Verifica o tratamento de registros inexistentes."""

        resposta = self.client.get(reverse("editar_produto", args=[99999]))

        self.assertEqual(resposta.status_code, 404)

    def test_exclusao_categoria_protegida(self):
        """Verifica o tratamento da exclusão bloqueada."""

        resposta = self.client.post(
            reverse("excluir_categoria", args=[self.categoria.pk]), follow=True
        )

        self.assertEqual(resposta.status_code, 200)
        self.assertTrue(Categoria.objects.filter(pk=self.categoria.pk).exists())
        self.assertContains(resposta, "Não é possível excluir")

    def test_editar_categoria(self):
        """Verifica a edição de uma categoria."""

        resposta = self.client.post(
            reverse("editar_categoria", args=[self.categoria.pk]),
            {
                "nome": "Informática",
                "descricao": "Produtos de informática",
            },
        )

        self.categoria.refresh_from_db()

        self.assertRedirects(resposta, reverse("listar_categorias"))
        self.assertEqual(self.categoria.nome, "Informática")

    def test_excluir_categoria(self):
        """Verifica a exclusão de categoria sem produtos."""

        categoria = Categoria.objects.create(nome="Móveis")

        resposta = self.client.post(reverse("excluir_categoria", args=[categoria.pk]))

        self.assertRedirects(resposta, reverse("listar_categorias"))
        self.assertFalse(Categoria.objects.filter(pk=categoria.pk).exists())
