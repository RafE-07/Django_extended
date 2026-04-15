from django.db import models

# Create your models here.


class book(models.Model):
    title = models.CharField(max_length=100)
    author = models.CharField(max_length=100)
    published_date = models.DateField()
    isbn = models.CharField(max_length=13)
    pages = models.IntegerField()
    cover_image = models.URLField()
    language = models.CharField(max_length=30)

    def __str__(self):
        return self.title