from django.urls import path
from .import views

app_name = "games"

urlpatterns = [
    path("<int:game_id>/", views.game_detail, name="detail"),
    path("category/<str:category>/", views.category_games, name="category"),
    path("search/", views.search_games, name="search"),
    path('<int:game_id>/buy/', views.buy_game, name='buy'),
    path("download/<int:game_id>/", views.download_game, name="download"),
]
