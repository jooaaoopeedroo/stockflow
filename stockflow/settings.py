"""Configurações do projeto StockFlow."""

import os
from pathlib import Path

from django.core.management.utils import get_random_secret_key

# Define o caminho da pasta principal do projeto
BASE_DIR = Path(__file__).resolve().parent.parent

# Usa uma chave do ambiente ou gera uma temporária
# Assim não precisamos deixar uma chave fixa no GitHub
SECRET_KEY = os.environ.get("DJANGO_SECRET_KEY") or get_random_secret_key()

# Mantém o modo de desenvolvimento ativo para visualizar possíveis erros
DEBUG = True

# Endereços permitidos para acessar o sistema
ALLOWED_HOSTS = ["localhost", "127.0.0.1"]

# Endereços confiáveis para permitir o envio dos formulários
CSRF_TRUSTED_ORIGINS = [
    "https://localhost:8000",
    "https://127.0.0.1:8000",
]

# Configuração para abrir o sistema pelo GitHub Codespaces
if os.environ.get("CODESPACE_NAME"):
    codespace_host = (
        f"{os.environ['CODESPACE_NAME']}-8000."
        f"{os.environ.get('GITHUB_CODESPACES_PORT_FORWARDING_DOMAIN', 'app.github.dev')}"
    )
    ALLOWED_HOSTS.append(codespace_host)
    CSRF_TRUSTED_ORIGINS.append(f"https://{codespace_host}")


# Aplicações instaladas no projeto, incluindo nosso app de produtos
INSTALLED_APPS = [
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",
    "produtos",
]

# Recursos usados pelo Django para segurança, sessões e mensagens
MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
]

# Indica onde está o arquivo principal de rotas
ROOT_URLCONF = "stockflow.urls"

# Configuração para o Django localizar e renderizar os arquivos HTML
TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [],
        "APP_DIRS": True,
        "OPTIONS": {
            "context_processors": [
                "django.template.context_processors.request",
                "django.contrib.auth.context_processors.auth",
                "django.contrib.messages.context_processors.messages",
            ],
        },
    },
]

# Configuração de entrada da aplicação no servidor WSGI
WSGI_APPLICATION = "stockflow.wsgi.application"

# Banco de dados SQLite usado para armazenar os registros
DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.sqlite3",
        "NAME": BASE_DIR / "db.sqlite3",
    }
}

# Validações de senha que já fazem parte do Django
AUTH_PASSWORD_VALIDATORS = [
    {
        "NAME": "django.contrib.auth.password_validation.UserAttributeSimilarityValidator",
    },
    {
        "NAME": "django.contrib.auth.password_validation.MinimumLengthValidator",
    },
    {
        "NAME": "django.contrib.auth.password_validation.CommonPasswordValidator",
    },
    {
        "NAME": "django.contrib.auth.password_validation.NumericPasswordValidator",
    },
]

# Define o idioma do sistema para português
LANGUAGE_CODE = "pt-br"

# Configura o horário de Brasília
TIME_ZONE = "America/Sao_Paulo"

USE_I18N = True

USE_TZ = True

# Endereço utilizado para arquivos estáticos como CSS, JS e imagens
STATIC_URL = "static/"

# Tipo de campo usado para gerar os IDs automaticamente
DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"
