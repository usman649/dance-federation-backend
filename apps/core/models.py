# Create your models here.
from django.db import models
from apps.abstraction.base_model import CreatedUpdatedAbstractModel


class Announcement(CreatedUpdatedAbstractModel):
    image = models.ImageField(upload_to="users/tournament")
    link = models.CharField(max_length=255)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.link

    class Meta:
        ordering = ["-created_at"]
