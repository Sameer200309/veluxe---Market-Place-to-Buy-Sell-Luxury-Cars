from django.contrib import admin
from .models import HeroBanner

@admin.register(HeroBanner)
class HeroBannerAdmin(admin.ModelAdmin):
    def has_add_permission(self, request):
        # Prevent adding more than one HeroBanner
        if HeroBanner.objects.exists():
            return False
        return True
