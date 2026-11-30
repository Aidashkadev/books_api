from rest_framework import serializers
from .models import Book


class BookSerializer(serializers.ModelSerializer):
    class Meta:
        model = Book
        fields = ["id", "title", "author", "year"]

    def validate_year(self, value):
        if value > 2026:
            raise serializers.ValidationError("Год не может быть из будущего")
        return value