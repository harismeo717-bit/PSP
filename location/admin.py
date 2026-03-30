from django.contrib import admin
from .models import Province, City


@admin.register(Province)
class ProvinceAdmin(admin.ModelAdmin):
    list_display = ["name", "name_ur"]


@admin.register(City)
class CityAdmin(admin.ModelAdmin):
    list_display = ["name", "province", "latitude", "longitude"]
    list_filter = ["province"]
    search_fields = ["name"]