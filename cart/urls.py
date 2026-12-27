from django.urls import path
from . import views


app_name = "cart"

urlpatterns = [
    path('', views.cart_view, name='view'),
    path('add/<int:game_id>/', views.cart_add, name='add'),
    path('remove/<int:game_id>/', views.cart_remove, name='remove'),
]