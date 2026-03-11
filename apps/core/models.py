# Create your models here.
from django.db import models

from apps.abstraction.base_model import CreatedUpdatedAbstractModel


class ContactMessage(CreatedUpdatedAbstractModel):
    full_name = models.CharField(max_length=100)
    email = models.EmailField()
    topic = models.CharField(max_length=100)
    message = models.TextField()

    def __str__(self):
        return f"{self.full_name}-{self.email}"


class Contact(CreatedUpdatedAbstractModel):
    address = models.CharField(max_length=123)
    phone_number = models.CharField(max_length=12)
    email = models.EmailField()
    youtube = models.CharField(max_length=150)
    instagram = models.CharField(max_length=150)
    main = models.BooleanField(default=False)

    def __str__(self):
        return self.address


class Announcement(CreatedUpdatedAbstractModel):
    image = models.ImageField(upload_to="users/tournament")
    link = models.CharField(max_length=255)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.link

    class Meta:
        ordering = ["-created_at"]
