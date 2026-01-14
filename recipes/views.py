from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Recipe

@login_required
def home(request):
    return render(request, 'home.html')

@login_required
def recipe_list(request):
    recipes = Recipe.objects.filter(author=request.user)
    return render(request, 'recipes/recipe_list.html', {'recipes': recipes})

@login_required
def recipe_detail(request, pk):
    recipe = get_object_or_404(Recipe, pk=pk, author=request.user)
    return render(request, 'recipes/recipe_detail.html', {'recipe': recipe})

@login_required
def recipe_create(request):
    if request.method == 'POST':
        title = request.POST.get('title')
        if title:
            Recipe.objects.create(
                title=title,
                description=request.POST.get('description', ''),
                instructions=request.POST.get('instructions', ''),
                prep_time=int(request.POST.get('prep_time', 0)),
                cook_time=int(request.POST.get('cook_time', 0)),
                servings=int(request.POST.get('servings', 1)),
                cuisine=request.POST.get('cuisine', ''),
                diet=request.POST.get('diet', ''),
                author=request.user
            )
            messages.success(request, "✅ Recipe saved!")
            return redirect('recipe_list')
    return render(request, 'recipes/recipe_form.html', {'title': 'Add New Recipe'})

@login_required
def recipe_update(request, pk):
    recipe = get_object_or_404(Recipe, pk=pk, author=request.user)
    if request.method == 'POST':
        recipe.title = request.POST.get('title', recipe.title)
        recipe.description = request.POST.get('description', recipe.description)
        recipe.instructions = request.POST.get('instructions', recipe.instructions)
        recipe.prep_time = int(request.POST.get('prep_time', recipe.prep_time))
        recipe.cook_time = int(request.POST.get('cook_time', recipe.cook_time))
        recipe.servings = int(request.POST.get('servings', recipe.servings))
        recipe.cuisine = request.POST.get('cuisine', recipe.cuisine)
        recipe.diet = request.POST.get('diet', recipe.diet)
        recipe.save()
        messages.success(request, "✅ Recipe updated!")
        return redirect('recipe_detail', pk=recipe.pk)
    return render(request, 'recipes/recipe_form.html', {'recipe': recipe, 'title': 'Edit Recipe'})