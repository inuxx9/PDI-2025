# catalog/models.py
from django.db import models

# Debes definir aquí las clases:
class Genre(models.Model):
    # ... campos ...
    pass

class Author(models.Model):
    # ... campos ...
    pass

class Book(models.Model):
    # ... campos y relaciones con Author y Genre ...
    pass

class BookInstance(models.Model):
    # ... campos y relación con Book ...
    pass