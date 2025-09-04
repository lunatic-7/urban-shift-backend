from django.contrib import admin
from .models import Property

@admin.register(Property)
class PropertyAdmin(admin.ModelAdmin):
    list_display = ("title", "location", "price", "price_unit", "propertyType", "bhk_rk", "is_featured")
    search_fields = ("title", "location", "propertyType")
    list_filter = ("propertyType", "price_unit", "bhk_rk", "is_featured", "availability")
