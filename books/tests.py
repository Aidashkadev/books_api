import pytest
import requests
from unittest.mock import patch
from rest_framework.test import APIClient
from .models import Book

pytestmark = pytest.mark.django_db
client = APIClient()


@pytest.fixture
def book():
    return Book.objects.create(title="Dune", author="Herbert", year=1965)


# ---------- ПОЗИТИВНЫЕ ----------
def test_list_200(book):
    r = client.get("/api/books/")
    assert r.status_code == 200 and len(r.json()) == 1


def test_detail_200(book):
    r = client.get(f"/api/books/{book.id}/")
    assert r.status_code == 200 and r.json()["title"] == "Dune"


def test_create_201():
    r = client.post("/api/books/", {"title": "1984", "author": "Orwell", "year": 1949}, format="json")
    assert r.status_code == 201


def test_delete_204(book):
    assert client.delete(f"/api/books/{book.id}/").status_code == 204


# ---------- НЕГАТИВНЫЕ ----------
def test_detail_404():
    assert client.get("/api/books/9999/").status_code == 404


def test_create_400_no_title():
    r = client.post("/api/books/", {"author": "X", "year": 2000}, format="json")
    assert r.status_code == 400


def test_create_400_future_year():
    r = client.post("/api/books/", {"title": "T", "author": "A", "year": 3000}, format="json")
    assert r.status_code == 400


def test_method_not_allowed_405(book):
    assert client.put("/api/books/", {}, format="json").status_code == 405


# ---------- СЕРВЕРНЫЕ ОШИБКИ ----------
def test_502_external_down():
    with patch("books.views.requests.get", side_effect=requests.ConnectionError):
        assert client.get("/api/external/").status_code == 502


def test_500_unexpected_error():
    with patch("books.views.BookListCreate.get_queryset", side_effect=Exception("boom")):
        assert client.get("/api/books/").status_code == 500