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
    list_display = ('id','name','job_title')
    list_filter = ('id','name','job_title')
    search_fields = ('id','name','job_title')

@admin.register(History)
class HistoryAdmin(admin.ModelAdmin):
    list_display = ('id','name','description')
    list_filter = ('id','name','description')
    search_fields = ('id','name','description')