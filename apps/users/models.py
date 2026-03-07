from django.utils.translation import gettext_lazy as _

from django.db import models


class City(models.Model):
    name = models.CharField(max_length=50)
    def __str__(self):
        return self.name


class Branch(models.Model):
    address = models.CharField(max_length=123)
    phone_number = models.CharField(max_length=12)
    def __str__(self):
        return self.address

class SocialMedia(models.Model):
    name = models.CharField(max_length=50)
    link = models.URLField()

    def __str__(self):
        return self.name

class Class(models.Model):
    name = models.CharField(max_length=50)

    def __str__(self):
        return self.name

class Club(models.Model):
    name = models.CharField(max_length=50)
    branch = models.ManyToManyField(Branch, null=True)
    social_media = models.ManyToManyField(SocialMedia, null=True)
    classes = models.ManyToManyField(Class, null=True)

    def __str__(self):
        return self.name


class StatusChoices(models.TextChoices):
    ACTIVE = 'active', _('Active')
    INACTIVE = 'inactive', _('Inactive')
    SUSPENDED = 'suspended', _('Suspended')
    PAUSED = 'paused', _('Paused')



class Judge(models.Model):
    full_name = models.CharField(max_length=50)
    image = models.ImageField(upload_to='users/judge')
    birthdate = models.DateField()
    referee_category = models.CharField(max_length=50)
    position = models.CharField(max_length=100)
    city = models.ForeignKey(City, on_delete=models.SET_NULL, null=True)
    status = models.CharField(max_length=100, choices=StatusChoices.choices, default=StatusChoices.ACTIVE)

    def __str__(self):
        return f"{self.full_name} - {self.referee_category} - {self.status}"


class Teacher(models.Model):
    full_name = models.CharField(max_length=50)
    image = models.ImageField(upload_to='users/teacher')
    birthdate = models.DateField()
    club = models.ForeignKey(Club, on_delete=models.SET_NULL, null=True)
    city = models.ForeignKey(City, on_delete=models.SET_NULL, null=True)
    status = models.CharField(max_length=100, choices=StatusChoices.choices, default=StatusChoices.ACTIVE)

    def __str__(self):
        return f"{self.full_name} - {self.club} - {self.status}"


class Student(models.Model):
    class GenderChoices(models.TextChoices):
        MALE = 'M', _('Male')
        FEMALE = 'F', _('Female')

    full_name = models.CharField(max_length=50)
    image = models.ImageField(upload_to='users/student')
    birthdate = models.DateField()
    gender = models.CharField(max_length=30, choices=GenderChoices.choices)
    classes = models.ForeignKey(Class, on_delete=models.SET_NULL, null=True)
    club = models.ForeignKey(Club, on_delete=models.SET_NULL, null=True)
    teacher = models.ForeignKey(Teacher, on_delete=models.SET_NULL, null=True)
    city = models.ForeignKey(City, on_delete=models.SET_NULL, null=True)
    points = models.IntegerField(default=0)
    status = models.CharField(max_length=100, choices=StatusChoices.choices, default=StatusChoices.ACTIVE)

    def __str__(self):
        return f"{self.full_name} - {self.club} - {self.classes} - {self.status}"