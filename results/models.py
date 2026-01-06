from django.db import models
from competitions.models import Competition
from users.models import Athlete
from django.utils.translation import gettext_lazy as _

class Result(models.Model):
    competition = models.ForeignKey(Competition, on_delete=models.CASCADE, verbose_name=_("Соревнование"))
    athlete = models.ForeignKey(Athlete, on_delete=models.CASCADE, verbose_name=_("Спортсмен"))
    distance = models.CharField(_("Дистанция"), max_length=50)
    time = models.CharField(_("Результат"), max_length=20)
    place = models.IntegerField(_("Место"))

    def __str__(self):
        return f"{self.athlete} — {self.distance} ({self.time})"


# Create your models here.
