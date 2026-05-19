from django.db import models

from django.db import models
from django.contrib.auth.models import User

class Item(models.Model):
    titre = models.CharField(max_length=200)
    description = models.TextField()
    categorie = models.CharField(max_length=100)
    image = models.ImageField(upload_to='items/')
    etat = models.CharField(max_length=50)
    disponible = models.BooleanField(default=True)
    owner = models.ForeignKey(User, on_delete=models.CASCADE)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.titre
