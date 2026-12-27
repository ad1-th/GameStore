"""
URL configuration for gamestore project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from . import views
from django.conf.urls.static import static
from django.conf import settings
from django.urls import path, include
from games import views as game_views
from orders import views as order_views

urlpatterns = [
    path('', game_views.home, name='home'),
    path('admin/', admin.site.urls),
    path('accounts/', include('accounts.urls')),
    path('game/', include('games.urls')),
    path('about/', game_views.about, name='about'),
    path('support/', game_views.support, name='support'),
    path('library/', include('library.urls')),
    path('wishlist/', include('wishlist.urls')),
    path('cart/',  include('cart.urls')),
    path('orders/', include('orders.urls')),
    
    ] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
