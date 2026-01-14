from django.contrib import admin
from .models import Recipe, Ingredient, RecipeIngredient, PantryItem

@admin.register(Recipe)
class RecipeAdmin(admin.ModelAdmin):
    list_display = ('title', 'author', 'cuisine', 'diet', 'created_at')

admin.site.register(Ingredient)
admin.site.register(RecipeIngredient)
admin.site.register(PantryItem)