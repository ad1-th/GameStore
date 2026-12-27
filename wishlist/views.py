from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from games.models import Game
from .models import Wishlist
from library.models import Library

# Create your views here.


@login_required
def wishlist_page(request):
    items = Wishlist.objects.filter(user=request.user)
    return render(request, "wishlist.html", {"items": items})


@login_required
def add_to_wishlist(request, game_id):
    game = get_object_or_404(Game, id=game_id)

    # Block if already owned
    if Library.objects.filter(user=request.user, game=game).exists():
        return redirect('games:detail', game_id=game.id)

    Wishlist.objects.get_or_create(
        user=request.user,
        game=game
    )

    return redirect('games:detail', game_id=game.id)


@login_required
def remove_from_wishlist(request, game_id):
    Wishlist.objects.filter(
        user=request.user,
        game_id=game_id
    ).delete()

    return redirect('wishlist')
