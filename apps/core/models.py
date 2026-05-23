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

    class Meta:
        verbose_name = "Contact Message"
        verbose_name_plural = "Contact Messages"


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


class AboutUs(CreatedUpdatedAbstractModel):
    name = models.CharField(max_length=255)
    description = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.name

    class Meta:
        ordering = ["-created_at"]
        verbose_name = "About Us"
        verbose_name_plural = "About Us"


class Management(CreatedUpdatedAbstractModel):
    name = models.CharField(max_length=255)
    job_title = models.CharField(max_length=255)
    image = models.ImageField(upload_to="management", blank=True, null=True)

    def __str__(self):
        return self.name

    class Meta:
        ordering = ["-created_at"]
        verbose_name = "Management"
        verbose_name_plural = "Managements"


class Club(CreatedUpdatedAbstractModel):
    name = models.CharField(max_length=50)
    address = models.CharField(max_length=255, null=True)
    image = models.ImageField(upload_to="club/", null=True)
    phone_number = models.CharField(max_length=14, null=True)
    instagram = models.CharField(max_length=255, null=True)
    management = models.ForeignKey(
        Management,
        on_delete=models.CASCADE,
        null=True,
        related_name="management",
    )

    def __str__(self):
        return self.name


class Goal(CreatedUpdatedAbstractModel):
    name = models.CharField(max_length=50)
    description = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.name

    class Meta:
        ordering = ["-created_at"]


class Club(CreatedUpdatedAbstractModel):
    name = models.CharField(max_length=50)
    address = models.CharField(max_length=255, null=True)
    image = models.ImageField(upload_to="club/", null=True)
    phone_number = models.CharField(max_length=14, null=True)
    instagram = models.CharField(max_length=255, null=True)
    management = models.ForeignKey(
        Management,
        on_delete=models.CASCADE,
        null=True,
        related_name="management",
    )

    def __str__(self):
        return self.name
class Official(CreatedUpdatedAbstractModel):
    full_name = models.CharField(max_length=255)
    image = models.ImageField(upload_to="officials", blank=True, null=True)
    phone_number = models.CharField(max_length=14, blank=True, null=True)
    email = models.EmailField()
    job_title = models.CharField(max_length=255, blank=True, null=True)

    def __str__(self):
        return self.full_name

    class Meta:
        ordering = ["-created_at"]


class City(CreatedUpdatedAbstractModel):
    name = models.CharField(max_length=255)

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "City"
        verbose_name_plural = "Cities"
