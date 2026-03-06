from django.contrib import admin

from apps.content.models import Gallery


@admin.register(Gallery)
class GalleryAdmin(admin.ModelAdmin):
    list_display = ["id", "image", "is_active"]
