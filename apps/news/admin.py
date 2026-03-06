from django.contrib import admin
from .models import (
    News,
    NewsGallery,
    NewsCategory
)
@admin.register(News)
class NewsAdmin(admin.ModelAdmin):
    list_display = ('name','description','image','category')
    list_filter =  ('name','description','category')
    search_fields = ('name','description','category')

@admin.register(NewsCategory)
class NewsCategoryAdmin(admin.ModelAdmin):
    list_display = ('name',)
    list_filter = ('name',)
    search_fields = ('name',)

@admin.register(NewsGallery)
class NewsGalleryAdmin(admin.ModelAdmin):
    list_display = ('news','image')
    list_filter = ('news',)
    search_fields = ('news',)