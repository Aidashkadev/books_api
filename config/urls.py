from django.contrib import admin
from django.http import JsonResponse
from django.urls import path
from books.views import BookListCreate, BookDetail, ExternalServiceView

urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/books/", BookListCreate.as_view()),
    path("api/books/<int:pk>/", BookDetail.as_view()),
    path("api/external/", ExternalServiceView.as_view()),
]


def handler404(request, exception):
    return JsonResponse({"error": "Not found"}, status=404)


def handler500(request):
    return JsonResponse({"error": "Server error"}, status=500)