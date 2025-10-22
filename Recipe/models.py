from django.db import models

# Create your models here.
class Recipe(models.Model):
    Recipe_name = models.CharField(max_length = 100)
    Recipe_Description = models.TextField(max_length = 350)
    Recipe_Image = models.ImageField(upload_to="Recipe")


