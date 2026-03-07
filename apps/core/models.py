from django.db import models
from apps.abstraction.base_model import CreatedUpdatedAbstractModel

class AboutUs(CreatedUpdatedAbstractModel):
    name = models.CharField(max_length=255)
    description = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.name

    class Meta:
        ordering = ['-created_at']

class Management(CreatedUpdatedAbstractModel):
    name = models.CharField(max_length=255)
    job_title = models.CharField(max_length=255)
    image = models.ImageField(upload_to="management", blank=True, null=True)

    def __str__(self):
        return self.name

    class Meta:
        ordering = ['-created_at']

class History(CreatedUpdatedAbstractModel):
    name = models.CharField(max_length=255)
    description = models.TextField(blank=True, null=True)
    image = models.ImageField(upload_to="history", blank=True, null=True)

    def __str__(self):
        return self.name

    class Meta:
        ordering = ['-created_at']