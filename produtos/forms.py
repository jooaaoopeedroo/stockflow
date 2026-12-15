from django import forms

from .models import Categoria, Produto


class CategoriaForm(forms.ModelForm):
    """Formulário de cadastro e edição de categorias."""

    class Meta:
        model = Categoria
        fields = ["nome", "descricao"]

        labels = {
            "nome": "Nome da categoria",
            "descricao": "Descrição",
        }

        widgets = {
            "nome": forms.TextInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "Digite o nome da categoria",
                }
            ),
            "descricao": forms.Textarea(
                attrs={
                    "class": "form-control",
                    "rows": 3,
                }
            ),
        }


class ProdutoForm(forms.ModelForm):
    """Formulário de cadastro e edição de produtos."""

    class Meta:
        model = Produto
        fields = [
            "nome",
            "descricao",
            "preco",
            "quantidade",
            "categoria",
        ]

        labels = {
            "nome": "Nome do produto",
            "descricao": "Descrição",
            "preco": "Preço (R$)",
            "quantidade": "Quantidade",
            "categoria": "Categoria",
        }

        widgets = {
            "nome": forms.TextInput(
                attrs={
                    "class": "form-control",
                }
            ),
            "descricao": forms.Textarea(
                attrs={
                    "class": "form-control",
                    "rows": 3,
                }
            ),
            "preco": forms.NumberInput(
                attrs={
                    "class": "form-control",
                    "min": "0",
                    "step": "0.01",
                }
            ),
            "quantidade": forms.NumberInput(
                attrs={
                    "class": "form-control",
                    "min": "0",
                }
            ),
            "categoria": forms.Select(
                attrs={
                    "class": "form-select",
                }
            ),
        }
