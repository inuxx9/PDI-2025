# catalog/admin.py
from django.contrib import admin
from .models import Author, Genre, Book, BookInstance # Importa los modelos

# Registra cada modelo que creaste:
admin.site.register(Author)
admin.site.register(Genre)
admin.site.register(Book)
admin.site.register(BookInstance)