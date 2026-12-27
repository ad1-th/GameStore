from datetime import date
from games.models import Game
from django.shortcuts import render

def home(request):
    trending_games = Game.objects.all()[:6]
    free_games = Game.objects.filter(category='free')[:6]
    upcoming_games = Game.objects.filter(release_date__gt=date.today())[:6]

    context = {
        'trending_games': trending_games,
        'free_games': free_games,
        'upcoming_games': upcoming_games,
    }

    return render(request, 'home.html', context)
