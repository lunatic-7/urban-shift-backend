from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):
    phone_number = models.CharField(max_length=15, unique=True, null=True, blank=True)
    favorites = models.ManyToManyField(
        "properties.Property",   # <-- app_label.ModelName
        related_name="favorited_by",
        blank=True
    )

    def __str__(self):
        return self.username
