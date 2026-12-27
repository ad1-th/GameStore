from django.contrib import admin
from .models import Game

# Register your models here.


@admin.register(Game)
class GameAdmin(admin.ModelAdmin):
    list_display = (
        'title',
        'is_trending',
        'is_free',
        'is_upcoming',
        'price'
    )

    def save_model(self, request, obj, form, change):
        if obj.is_free or obj.is_upcoming:
            obj.is_trending = False
        super().save_model(request, obj, form, change)