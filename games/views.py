from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from .models import Game
from library.models import Library
from orders.models import Order
from django.db.models import Q
from django.http import FileResponse, Http404


def home(request):
    trending_games = Game.objects.filter(is_trending=True, is_free=False, is_upcoming=False)[:4]
    # free_games = Game.objects.filter(is_free=True, is_upcoming=False)[:4]
    upcoming_games = Game.objects.filter(is_upcoming=True)[:4]

    return render(request, "home.html", {
        "trending_games": trending_games,
        # "free_games": free_games,
        "upcoming_games": upcoming_games,
    })



def about(request):
    return render(request, 'about.html')


def support(request):
    return render(request, 'support.html')


def game_detail(request, game_id):
    game = get_object_or_404(Game, id=game_id)

    owned = False
    if request.user.is_authenticated:
        owned = Library.objects.filter(user=request.user, game=game).exists()

    return render(request, "game_detail.html", {
        "game": game,
        "owned": owned
    })


@login_required
def buy_game(request, game_id):
    game = get_object_or_404(Game, id=game_id)

    if game.is_upcoming:     # Block upcoming games
        return redirect('games:detail', game_id=game.id)

    already_owned = Library.objects.filter( user=request.user, game=game ).exists()

    if already_owned:
        return redirect('games:detail', game_id=game.id)

    price = 0
    if not game.is_free:
        price = game.price

    Order.objects.create( user=request.user, game=game, amount=price)
    Library.objects.create( user=request.user, game=game )

    return redirect('library:library')


def category_games(request, category):
    games = Game.objects.filter(category=category, is_upcoming=False)

    category_name = dict(Game.CATEGORY_CHOICES).get(category, category)

    return render(request, "category_games.html", {
        "games": games,
        "category_name": category_name
    })


def search_games(request):
    query = request.GET.get("q", "")

    games = Game.objects.filter(
        Q(title__icontains=query) |
        Q(category__icontains=query),
        is_upcoming=False
    )

    return render(request, "search_results.html", {
        "query": query,
        "games": games
    })


@login_required
def download_game(request, game_id):
    game = get_object_or_404(Game, id=game_id)

    # Check ownership
    owned = Library.objects.filter(user=request.user, game=game).exists()
    if not owned:
        raise Http404("You do not own this game")

    if not game.download_file:
        raise Http404("Download not available")

    return FileResponse(
        game.download_file.open("rb"),
        as_attachment=True,
        filename=game.download_file.name
    )