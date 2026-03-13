from django.contrib import admin
from .models import News, NewsGallery, NewsCategory


class NewsGalleryInline(admin.TabularInline):
    model = NewsGallery
    extra = 1


@admin.register(News)
class NewsAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "description", "category")
    list_filter = ("id", "name", "description", "category")
    search_fields = ("id", "name", "description", "category")
    inlines = (NewsGalleryInline,)


@admin.register(NewsCategory)
class NewsCategoryAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "name",
    )
    list_filter = (
        "id",
        "name",
    )
    search_fields = (
        "id",
        "name",
    )


@admin.register(NewsGallery)
class NewsGalleryAdmin(admin.ModelAdmin):
    list_display = ("id", "news", "image")
    list_filter = (
        "id",
        "news",
    )
    search_fields = (
        "id",
        "news",
    )
