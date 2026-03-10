# Register your models here.
from django.contrib import admin

from apps.core.models import ContactMessage, Contact


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ["id", "full_name", "email", "message"]
    search_fields = ["id", "full_name", "email", "message"]
    list_filter = ["created_at"]

@admin.register(Contact)
class Contact(admin.ModelAdmin):
    list_display = ["id", "email", "phone_number", "address"]
