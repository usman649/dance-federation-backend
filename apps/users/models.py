from django.utils.translation import gettext_lazy as _
from apps.abstraction.base_model import CreatedUpdatedAbstractModel
from django.db import models


class City(CreatedUpdatedAbstractModel):
    name = models.CharField(max_length=50)
    def __str__(self):
        return self.name



class Class(CreatedUpdatedAbstractModel):
    name = models.CharField(max_length=50)

    def __str__(self):
        return self.name

class Club(CreatedUpdatedAbstractModel):
    name = models.CharField(max_length=50)
    image = models.ImageField(upload_to='club/', null=True)

    def __str__(self):
        return self.name

class SocialMedia(CreatedUpdatedAbstractModel):
    club = models.ForeignKey(Club, on_delete=models.CASCADE, null=True)
    name = models.CharField(max_length=50)
    link = models.CharField(max_length=200)

    def __str__(self):
        return self.name

class Branch(CreatedUpdatedAbstractModel):
    club = models.ForeignKey(Club, on_delete=models.CASCADE, null=True)
    address = models.CharField(max_length=123)
    phone_number = models.CharField(max_length=12)
    def __str__(self):
        return self.address


class StatusChoices(models.TextChoices):
    ACTIVE = 'active', _('Active')
    INACTIVE = 'inactive', _('Inactive')
    SUSPENDED = 'suspended', _('Suspended')
    PAUSED = 'paused', _('Paused')



class Judge(CreatedUpdatedAbstractModel):
    full_name = models.CharField(max_length=50)
    image = models.ImageField(upload_to='users/judge')
    birthdate = models.DateField()
    referee_category = models.CharField(max_length=50)
    position = models.CharField(max_length=100)
    city = models.ForeignKey(City, on_delete=models.SET_NULL, null=True)
    status = models.CharField(max_length=100, choices=StatusChoices.choices, default=StatusChoices.ACTIVE)

    def __str__(self):
        return f"{self.full_name} - {self.referee_category} - {self.status}"


class Teacher(CreatedUpdatedAbstractModel):
    full_name = models.CharField(max_length=50)
    image = models.ImageField(upload_to='users/teacher')
    birthdate = models.DateField()
    club = models.ForeignKey(Club, on_delete=models.SET_NULL, null=True)
    city = models.ForeignKey(City, on_delete=models.SET_NULL, null=True)
    status = models.CharField(max_length=100, choices=StatusChoices.choices, default=StatusChoices.ACTIVE)

    def __str__(self):
        return f"{self.full_name} - {self.club} - {self.status}"


class Student(CreatedUpdatedAbstractModel):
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
    points = models.FloatField(default=0)
    status = models.CharField(max_length=100, choices=StatusChoices.choices, default=StatusChoices.ACTIVE)

    def __str__(self):
        return f"{self.full_name} - {self.club} - {self.classes} - {self.status}"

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

