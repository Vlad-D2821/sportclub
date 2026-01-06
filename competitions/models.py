from django.db import models
from django.contrib.auth.models import User
from django.utils.translation import gettext_lazy as _

class Competition(models.Model):
    title = models.CharField(_("Название"), max_length=200)
    date = models.DateField(_("Дата"))
    location = models.CharField(_("Место проведения"), max_length=200)
    created_by = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name=_("Создатель"))

    def __str__(self):
        return self.title


# Create your models here.
