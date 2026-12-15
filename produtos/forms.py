from django import forms

from .models import Categoria, Produto


class CategoriaForm(forms.ModelForm):
    """Formulário de cadastro e edição de categorias."""

    class Meta:
        # Modelo que será usado nesse formulário
        model = Categoria

        # Campos que vão aparecer na tela de cadastro
        fields = ["nome", "descricao"]

        # Nomes dos campos exibidos para o usuário
        labels = {
            "nome": "Nome da categoria",
            "descricao": "Descrição",
        }

        # Configuração da aparência dos campos com Bootstrap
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
        # Utiliza o modelo Produto
        model = Produto

        # Informações que aparecem no formulário do produto
        fields = [
            "nome",
            "descricao",
            "preco",
            "quantidade",
            "categoria",
        ]

        # Define como o nome de cada campo vai aparecer na tela
        labels = {
            "nome": "Nome do produto",
            "descricao": "Descrição",
            "preco": "Preço (R$)",
            "quantidade": "Quantidade",
            "categoria": "Categoria",
        }

        # Personalização dos campos do formulário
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
            # Campo numérico para informar o preço em reais
            "preco": forms.NumberInput(
                attrs={
                    "class": "form-control",
                    "min": "0",
                    "step": "0.01",
                }
            ),
            # A quantidade deve começar a partir de zero
            "quantidade": forms.NumberInput(
                attrs={
                    "class": "form-control",
                    "min": "0",
                }
            ),
            # Lista para selecionar uma categoria já cadastrada
            "categoria": forms.Select(
                attrs={
                    "class": "form-select",
                }
            ),
        }
