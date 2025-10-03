# accounts/admin.py
from django.contrib import admin
from django.utils.html import format_html
from .models import User

@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    list_display = ('full_name', 'email', 'date_of_birth', 'email_verified', 'document_status', 'view_license_front', 'view_selfie')
    list_filter = ('is_email_verified', 'is_document_approved')
    search_fields = ('full_name', 'email')
    readonly_fields = ('preview_license_front', 'preview_selfie')

    fieldsets = (
        (None, {
            'fields': ('full_name', 'email', 'password', 'date_of_birth', 'is_email_verified', 'is_document_approved')
        }),
        ('Documents', {
            'fields': ('driving_license_front', 'preview_license_front','selfie', 'preview_selfie')
        }),
    )

    def email_verified(self, obj):
        return "✅" if obj.is_email_verified else "❌"
    email_verified.short_description = "Email Verified"

    def document_status(self, obj):
        return "✅ Approved" if obj.is_document_approved else "⏳ Pending"
    document_status.short_description = "Document Status"

    def view_license_front(self, obj):
        if obj.driving_license_front:
            return format_html('<a href="{}" target="_blank">View Front</a>', obj.driving_license_front.url)
        return "No File"
    view_license_front.short_description = "License Front"

    def view_selfie(self, obj):
        if obj.selfie:
            return format_html('<a href="{}" target="_blank">View Selfie</a>', obj.selfie.url)
        return "No File"
    view_selfie.short_description = "Selfie"

    def preview_license_front(self, obj):
        if obj.driving_license_front:
            return format_html('<img src="{}" style="max-height:200px;">', obj.driving_license_front.url)
        return "No Image"

    def preview_selfie(self, obj):
        if obj.selfie:
            return format_html('<img src="{}" style="max-height:200px;">', obj.selfie.url)
        return "No Image"
