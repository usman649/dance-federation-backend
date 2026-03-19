from django.db import models
from apps.abstraction.base_model import CreatedUpdatedAbstractModel


class Tournament(CreatedUpdatedAbstractModel):
    date = models.DateField()
    rank = models.CharField(max_length=255)
    name = models.CharField(max_length=255)
    city = models.ForeignKey("core.City", on_delete=models.SET_NULL, null=True)
    organizer = models.CharField(max_length=255)
    сounting_commission = models.CharField(max_length=255)

    def __str__(self):
        return self.name


class Category(CreatedUpdatedAbstractModel):
    name = models.CharField(max_length=255)

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "Category"
        verbose_name_plural = "Categories"


class Programm(CreatedUpdatedAbstractModel):
    name = models.CharField(max_length=255)

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "Program"
        verbose_name_plural = "Programms"


class File(CreatedUpdatedAbstractModel):
    name = models.CharField(max_length=150, null=True)
    tournament = models.ForeignKey(
        "tournament.Tournament",
        on_delete=models.CASCADE,
        related_name="files",
        null=True,
    )
    file = models.FileField(upload_to="tournaments/files")

    def __str__(self):
        return self.tournament.name if self.tournament else self.file.name

    class Meta:
        ordering = ["-created_at"]
