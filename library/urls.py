from django.urls import path
from .views import library_view


app_name = "library"

urlpatterns = [
    path('', library_view, name='library'),
]
