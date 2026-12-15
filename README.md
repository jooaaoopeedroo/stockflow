
# StockFlow

## Sistema de Gerenciamento de Estoque

O StockFlow é uma aplicação web desenvolvida para auxiliar
no gerenciamento de produtos e categorias de um estoque,
permitindo o cadastro, a consulta, a edição e a exclusão
de registros de maneira simples e organizada.

O projeto foi desenvolvido como atividade individual da
Avaliação Somativa N3 da unidade curricular de Programação
de Aplicativos, do curso Técnico em Desenvolvimento de
Sistemas do SENAI Aparecida de Goiânia.

## Objetivo

Facilitar o controle de produtos, permitindo organizar
os itens por categorias, consultar preços e acompanhar
as quantidades disponíveis em estoque.

## Tecnologias utilizadas

- Python
- Django 5.2
- SQLite
- HTML5
- CSS3
- Bootstrap 5
- Git
- GitHub
- GitHub Codespaces

## Funcionalidades

- Painel inicial com indicadores de estoque.
- Cadastro de produtos.
- Listagem de produtos.
- Edição de produtos.
- Exclusão de produtos.
- Cadastro de categorias.
- Listagem de categorias.
- Edição de categorias.
- Exclusão de categorias.
- Pesquisa por nome.
- Filtro de produtos por categoria.
- Validação dos dados inseridos.
- Mensagens de sucesso e erro.
- Interface responsiva.

## Arquitetura

O sistema utiliza o padrão MVT do Django:

- Model: representa os dados e as regras do banco.
- View: processa as requisições e as regras de negócio.
- Template: apresenta as informações ao usuário.

## Banco de dados

O sistema possui dois Models relacionados.

### Categoria

- ID
- Nome
- Descrição

### Produto

- ID
- Nome
- Descrição
- Preço
- Quantidade
- Categoria

O relacionamento entre Categoria e Produto é do tipo
um para muitos (1:N), implementado por meio de ForeignKey.

Uma categoria pode possuir vários produtos, enquanto
cada produto pertence a uma única categoria.

## Regras de negócio

- O preço não pode ser negativo.
- A quantidade em estoque não pode ser negativa.
- Cada produto deve possuir uma categoria.
- Não é permitido cadastrar categorias com nomes iguais.
- Categorias com produtos vinculados não podem ser excluídas.
- A exclusão de registros exige confirmação.

## Segurança

O projeto utiliza os seguintes mecanismos:

- Proteção CSRF nos formulários POST.
- Validação de entradas com ModelForm.
- Tratamento de registros inexistentes com get_object_or_404.
- Proteção de relacionamentos com on_delete=PROTECT.
- Arquivo .gitignore para proteger arquivos locais.
- Configuração de origens confiáveis para o Codespaces.

O servidor Django está configurado para desenvolvimento
e demonstração acadêmica, não para produção.

## Instalação e execução

### 1. Clonar o repositório

```bash
git clone https://github.com/jooaaoopeedroo/stockflow.git
cd stockflow
```

### 2. Criar o ambiente virtual

```bash
python3 -m venv venv
```

### 3. Ativar o ambiente virtual

No macOS ou Linux:

```bash
source venv/bin/activate
```

No Windows:

```bash
venv\Scripts\activate
```

### 4. Instalar as dependências

```bash
pip install -r requirements.txt
```

### 5. Executar as migrações

```bash
python manage.py migrate
```

### 6. Iniciar o servidor

```bash
python manage.py runserver
```

Acesse pelo navegador:

http://127.0.0.1:8000/

No GitHub Codespaces, utilize:

```bash
python manage.py runserver 0.0.0.0:8000
```

Abra a porta 8000 pelo painel de portas do Codespaces.

## Testes automatizados

O projeto possui uma suíte de 17 testes utilizando
django.test.TestCase.

Os testes abrangem os Models, relacionamentos,
validações, cadastro, edição, exclusão, listagem,
busca e tratamento de registros inexistentes.

Para executar os testes:

```bash
python manage.py test
```

## Estrutura do projeto

- stockflow/: configurações principais do Django.
- produtos/models.py: Models do sistema.
- produtos/forms.py: formulários e validações.
- produtos/views.py: funcionalidades e regras de negócio.
- produtos/urls.py: rotas do aplicativo.
- produtos/templates/: páginas HTML.
- produtos/migrations/: migrações do banco de dados.
- produtos/tests.py: testes automatizados.
- requirements.txt: dependências do projeto.
- .gitignore: arquivos ignorados pelo Git.

## Uso de inteligência artificial

A inteligência artificial foi utilizada como ferramenta
de apoio durante o desenvolvimento, auxiliando na
estruturação do projeto, implementação de funcionalidades
e identificação de erros.

As sugestões e decisões tomadas durante o desenvolvimento
são registradas no diário de bordo da atividade.

## Instituição

SENAI Aparecida de Goiânia

Curso Técnico em Desenvolvimento de Sistemas

Unidade Curricular: Programação de Aplicativos

Avaliação Somativa N3 — 2026
