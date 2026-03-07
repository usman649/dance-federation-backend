from django.contrib import admin
from .models import (
    AboutUs,
    Management,
    History
)

@admin.register(AboutUs)
class AboutUsAdmin(admin.ModelAdmin):
    list_display = ('id','name','description')
    list_filter = ('id','name','description')
    search_fields = ('id','name','description')

@admin.register(Management)
class ManagementAdmin(admin.ModelAdmin):
    list_display = ('id','name','job_title','about_us')
    list_filter = ('id','name','job_title','about_us')
    search_fields = ('id','name','job_title','about_us')

@admin.register(History)
class HistoryAdmin(admin.ModelAdmin):
    list_display = ('id','name','description','about_us')
    list_filter = ('id','name','description','about_us')
    search_fields = ('id','name','description','about_us')