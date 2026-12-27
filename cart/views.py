from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Cart, CartItem
from games.models import Game
from library.models import Library

# Create your views here.

@login_required
def cart_view(request):
    cart, created = Cart.objects.get_or_create(user=request.user)
    items = cart.items.select_related('game')

    total = sum(
        item.game.price for item in items if not item.game.is_free
    )

    return render(request, "cart/cart.html", {
        "items": items,
        "total": total
    })


@login_required
def cart_add(request, game_id):
    game = get_object_or_404(Game, id=game_id)

    # Block upcoming games
    if game.is_upcoming:
        return redirect('games:detail', game_id=game.id)

    # Block owned games
    if Library.objects.filter(user=request.user, game=game).exists():
        return redirect('games:detail', game_id=game.id)

    cart, created = Cart.objects.get_or_create(user=request.user)

    CartItem.objects.get_or_create(
        cart=cart,
        game=game
    )

    return redirect('cart:view')


@login_required
def cart_remove(request, game_id):
    cart = get_object_or_404(Cart, user=request.user)
    CartItem.objects.filter(cart=cart, game_id=game_id).delete()
    return redirect('cart:view')