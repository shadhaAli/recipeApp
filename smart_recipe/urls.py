from django.contrib import admin
from django.urls import path, include
from django.views.generic import RedirectView
from django.contrib.auth import views as auth_views
from recipes import views as recipe_views

urlpatterns = [
    path('admin/', admin.site.urls),
    
    # Auth URLs
    path('accounts/login/', auth_views.LoginView.as_view(), name='login'),
    path('accounts/logout/', auth_views.LogoutView.as_view(next_page='home'), name='logout'),
    
    # App URLs
    path('', include('recipes.urls')),
    path('', RedirectView.as_view(url='/home/')),
]