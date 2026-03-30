from django.contrib import admin
from .models import Ad, AdImage, Category


class AdImageInline(admin.TabularInline):
    model = AdImage
    extra = 3


@admin.register(Ad)
class AdAdmin(admin.ModelAdmin):
    list_display = [
        "title",
        "category",
        "price",
        "city",
        "condition",
        "is_active",
    ]
    list_filter = ["category", "condition", "is_active", "city"]
    search_fields = ["title", "description"]
    inlines = [AdImageInline]


admin.site.register(Category)