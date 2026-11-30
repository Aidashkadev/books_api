import requests
from rest_framework import generics, status
from rest_framework.views import APIView
from rest_framework.response import Response
from .models import Book
from .serializers import BookSerializer


class BookListCreate(generics.ListCreateAPIView):  # LIST
    queryset = Book.objects.all()
    serializer_class = BookSerializer


class BookDetail(generics.RetrieveUpdateDestroyAPIView):  # DETAIL
    queryset = Book.objects.all()
    serializer_class = BookSerializer


class ExternalServiceView(APIView):
    """Ходит во внешний сервис. Если он недоступен, отдаёт 502."""

    def get(self, request):
        try:
            r = requests.get("https://openlibrary.org/search.json?q=python", timeout=3)
            r.raise_for_status()
            return Response({"found": r.json().get("numFound")})
        except requests.RequestException:
            return Response(
                {"error": "Bad Gateway: внешний сервис недоступен"},
                status=status.HTTP_502_BAD_GATEWAY,
            )