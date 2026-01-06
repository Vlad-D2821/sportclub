from django.db import models
from django.contrib.auth.models import User
from django.utils.translation import gettext_lazy as _

class Athlete(models.Model):
    full_name = models.CharField(_("ФИО"), max_length=150)
    birth_year = models.IntegerField(_("Год рождения"))    # TODO: English
    created_by = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name=_("Добавил"))

    def __str__(self):
        return self.full_name



