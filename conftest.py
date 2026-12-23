from __future__ import annotations

import logging

import pytest

from django.contrib.auth import get_user_model
from django.utils import timezone

from core.models import Workspace


logging.disable(logging.CRITICAL)


@pytest.fixture(autouse=True)
def use_test_settings(settings):
    settings.DEBUG = False

    settings.EMAIL_BACKEND = "django.core.mail.backends.locmem.EmailBackend"

    settings.MIDDLEWARE = [
        middleware for middleware in settings.MIDDLEWARE if middleware != "whitenoise.middleware.WhiteNoiseMiddleware"
    ]

    # Use a faster password hasher
    settings.PASSWORD_HASHERS = ["django.contrib.auth.hashers.MD5PasswordHasher"]

    settings.STORAGES = {"staticfiles": {"BACKEND": "django.contrib.staticfiles.storage.StaticFilesStorage"}}

    settings.WHITENOISE_AUTOREFRESH = True


@pytest.fixture
def user(db):
    User = get_user_model()
    return User.objects.create_user(
        username="testuser",
        password="password123",
    )


@pytest.fixture
def another_user(db):
    User = get_user_model()
    return User.objects.create_user(
        username="anotheruser",
        password="password123",
    )


@pytest.fixture
def workspace(db):
    return Workspace.objects.create(
        name="Home Lab",
        slug="home-lab",
    )


@pytest.fixture
def another_workspace(db):
    return Workspace.objects.create(
        name="Work Lab",
        slug="work-lab",
    )


@pytest.fixture
def now():
    return timezone.now()
