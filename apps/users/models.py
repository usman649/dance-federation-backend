from apps.abstraction.base_model import CreatedUpdatedAbstractModel
from django.db import models


class Class(CreatedUpdatedAbstractModel):
    name = models.CharField(max_length=50)

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "Class"
        verbose_name_plural = "Classes"


class SocialMedia(CreatedUpdatedAbstractModel):
    club = models.ForeignKey("core.Club", on_delete=models.CASCADE, null=True)
    name = models.CharField(max_length=50)
    link = models.CharField(max_length=200)

    def __str__(self):
        return self.name


class Branch(CreatedUpdatedAbstractModel):
    club = models.ForeignKey("core.Club", on_delete=models.CASCADE, null=True)
    address = models.CharField(max_length=123)
    phone_number = models.CharField(max_length=12)

    def __str__(self):
        return self.address

    class Meta:
        verbose_name = "Branch"
        verbose_name_plural = "Branches"


class Judge(CreatedUpdatedAbstractModel):
    full_name = models.CharField(max_length=50)
    image = models.ImageField(upload_to="users/judge")
    birthdate = models.DateField()
    license_date = models.DateField(null=True)
    referee_category = models.CharField(max_length=50)

    def __str__(self):
        return f"{self.full_name} - {self.referee_category}"


class Teacher(CreatedUpdatedAbstractModel):
    full_name = models.CharField(max_length=50)
    image = models.ImageField(upload_to="users/teacher")
    birthdate = models.DateField()
    license_date = models.DateField(null=True)
    club = models.ForeignKey("core.Club", on_delete=models.SET_NULL, null=True)

    def __str__(self):
        return f"{self.full_name} - {self.club}"


class Student(CreatedUpdatedAbstractModel):
    full_name = models.CharField(max_length=50)
    image = models.ImageField(upload_to="users/student")
    birthdate = models.DateField()
    classes = models.ForeignKey(Class, on_delete=models.SET_NULL, null=True)
    club = models.ForeignKey("core.Club", on_delete=models.SET_NULL, null=True)
    teacher = models.ForeignKey(Teacher, on_delete=models.SET_NULL, null=True)
    city = models.ForeignKey("core.City", on_delete=models.SET_NULL, null=True)

    def __str__(self):
        return f"{self.full_name} - {self.club} - {self.classes}"
