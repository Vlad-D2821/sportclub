from django.db import models
from django.contrib.auth.models import User

class Athlete(models.Model):
    name = models.CharField(max_length=100)
    age = models.PositiveIntegerField()
    club = models.CharField(max_length=100, blank=True)

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='athletes'
    )

    def __str__(self):
        return self.name
