from django.shortcuts import render, redirect
from .models import *
from django.http import HttpResponse
# Create your views here.
def Recipe_view(request):
    if request.method == "POST":

        data = request.POST
        recipe_image = request.FILES.get('Recipe_Image')
        recipe_name = data.get('Recipe_name')
        recipe_description = data.get('Recipe_Description')

        
        Recipe.objects.create(
            Recipe_name =  recipe_name,
            Recipe_Description = recipe_description,
            Recipe_Image = recipe_image,

        )

        return redirect('/Recipe/')
    queryset = Recipe.objects.all()
    context = {'Recipe_view': queryset}


  
    
    
    return render(request,'index.html',context)

def delete_recipe(request, id):
    queryset = Recipe.objects.get(id = id)
    queryset.delete()

    return redirect('/Recipe/')

def update_recipe(request, id):
    queryset = Recipe.objects.get(id = id)

    if request.method == "POST":

        data = request.POST
        recipe_image = request.FILES.get('Recipe_Image')
        recipe_name = data.get('Recipe_name')
        recipe_description = data.get('Recipe_Description')

        queryset.Recipe_name = recipe_name
        queryset.Recipe_Description= recipe_description

        if recipe_image:
            queryset.Recipe_Image = recipe_image

        queryset.save()
        return redirect('/Recipe/')

    context = {'Recipe':queryset}
    return render(request, 'update_recipe.html',context)
    




