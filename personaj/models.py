from django.db import models
class Personaj(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()
    power = models.CharField(max_length=150)
    skill = models.TextField()
    img_url = models.URLField()
    game = models.CharField(max_length=100)

    def __str__(self):
        return self.name
# Create your models here.
