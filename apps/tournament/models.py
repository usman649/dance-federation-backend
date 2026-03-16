from django.db import models
from apps.abstraction.base_model import CreatedUpdatedAbstractModel


class City(CreatedUpdatedAbstractModel):
    name = models.CharField(max_length=255)

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "City"
        verbose_name_plural = "Cities"


class Tournament(CreatedUpdatedAbstractModel):
    date = models.DateField()
    rank = models.CharField(max_length=255)
    name = models.CharField(max_length=255)
    city = models.ForeignKey("tournament.City", on_delete=models.SET_NULL, null=True)
    organizer = models.CharField(max_length=255)
    сounting_commission = models.CharField(max_length=255)

    def __str__(self):
        return self.name


class TournamentGroup(CreatedUpdatedAbstractModel):
    tournament = models.ForeignKey(
        "tournament.Tournament", on_delete=models.CASCADE, related_name="groups"
    )

    name = models.CharField(max_length=255)
    date = models.DateField()
    category = models.ForeignKey(
        "tournament.Category", on_delete=models.SET_NULL, null=True
    )
    programm = models.ForeignKey(
        "tournament.Programm", on_delete=models.SET_NULL, null=True
    )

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
        verbose_name_plural = "Programmes"


class JudgePanel(CreatedUpdatedAbstractModel):
    judge = models.ForeignKey(
        "users.Judge", on_delete=models.CASCADE, related_name="judges"
    )
    tournament_group = models.ForeignKey(
        "tournament.Round",
        on_delete=models.CASCADE,
        related_name="tournament_group_judges",
    )

    def __str__(self):
        return self.judge.full_name


class Round(models.Model):
    group = models.ForeignKey(
        "TournamentGroup", on_delete=models.CASCADE, related_name="rounds"
    )
    number = models.PositiveIntegerField()
    round_name = models.CharField(max_length=100)
    dance = models.CharField(max_length=255, null=True)

    class Meta:
        ordering = ["number"]

    def __str__(self):
        return self.round_name


class RoundResult(CreatedUpdatedAbstractModel):
    round = models.ForeignKey("tournament.Round", on_delete=models.CASCADE)
    dancer = models.ForeignKey("users.Student", on_delete=models.CASCADE)
    number = models.PositiveIntegerField()
    place = models.PositiveIntegerField()
    ratings = models.PositiveIntegerField()
    sum = models.FloatField()


class FinalResult(models.Model):
    group = models.ForeignKey(
        "tournament.TournamentGroup",
        on_delete=models.CASCADE,
        related_name="final_results",
    )

    place = models.PositiveIntegerField()
    number = models.PositiveIntegerField()

    dancer = models.ForeignKey(
        "users.Student", on_delete=models.CASCADE, related_name="results"
    )

    points = models.FloatField()

    class Meta:
        ordering = ["place"]

    def __str__(self):
        return self.dancer.full_name


class File(CreatedUpdatedAbstractModel):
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
