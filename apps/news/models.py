from django.db import models
from ..abstraction.base_model import CreatedUpdatedAbstractModel
from django.utils.translation import gettext_lazy as _
from ckeditor.fields import RichTextField


class News(CreatedUpdatedAbstractModel):
    class Category(models.TextChoices):
        NEWS = "news", _("News")
        ANNOUNCEMENTS = "announcements", _("Announcements")

    name = models.CharField(max_length=255)
    description = RichTextField(null=True)
    image = models.ImageField(upload_to="news", blank=True, null=True)
    category = models.CharField(choices=Category.choices, default=Category.NEWS)
    link = models.URLField(blank=True, null=True)

    def __str__(self):
        return self.name

    class Meta:
        ordering = ["-created_at"]
        verbose_name = "News"
        verbose_name_plural = "News"


class NewsGallery(CreatedUpdatedAbstractModel):
    news = models.ForeignKey(
        "News", on_delete=models.CASCADE, blank=True, null=True, related_name="images"
    )
    image = models.ImageField(upload_to="news_gallery", blank=True, null=True)

    class Meta:
        ordering = ["-created_at"]
        verbose_name = "News Gallery"
        verbose_name_plural = "News Galleries"
