from django.db import models
from django.core.validators import MinValueValidator

# Create your models here.
class Book(models.Model):
    title = models.CharField(max_length=50)
    author = models.CharField(max_length=50)
    genre = models.CharField(max_length=50)
    publication_year = models.IntegerField()
    ISBN = models.IntegerField()
    copies_available = models.CharField(max_length=50)
    

    def __str__(self):
        return f"{self.title} {self.author}"