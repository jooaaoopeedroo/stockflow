from decimal import Decimal

from django.core.validators import MinValueValidator
from django.db import models


class Categoria(models.Model):
    """Representa uma categoria de produtos."""

    # Nome da categoria, não pode ter nomes repetidos
    nome = models.CharField(max_length=100, unique=True)

    # A descrição não é obrigatória
    descricao = models.TextField(blank=True)

    # Retorna o nome da categoria
    def __str__(self):
        return self.nome


class Produto(models.Model):
    """Representa um produto cadastrado no estoque."""

    # Informações básicas do produto
    nome = models.CharField(max_length=150)
    descricao = models.TextField(blank=True)

    # O preço tem duas casas decimais e não pode ser negativo
    preco = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        validators=[MinValueValidator(Decimal("0.00"))],
    )

    # Quantidade de produtos disponíveis no estoque
    quantidade = models.PositiveIntegerField(default=0)

    # Aqui fazemos a ligação do produto com a categoria
    # O PROTECT não deixa excluir uma categoria que ainda tem produtos
    categoria = models.ForeignKey(
        Categoria,
        on_delete=models.PROTECT,
        related_name="produtos",
    )

    # Mostra o nome do produto
    def __str__(self):
        return self.nome
