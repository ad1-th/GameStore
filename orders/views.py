from django.shortcuts import render,redirect
from django.contrib.auth.decorators import login_required
from .models import Order
from cart.models import Cart
from library.models import Library

# Create your views here.

@login_required
def my_orders(request):
    orders = Order.objects.filter(user=request.user).order_by('-created_at')

    return render(request, "orders/my_orders.html", {
        "orders": orders
    })


@login_required
def payment_view(request):
    cart = Cart.objects.get(user=request.user)

    if request.method == "POST":
        for item in cart.items.all():
            Order.objects.create(
                user=request.user,
                game=item.game,
                amount=item.game.price or 0
            )

            Library.objects.get_or_create(
                user=request.user,
                game=item.game
            )

        cart.items.all().delete()

        return redirect("library:library")

    return render(request, "orders/payment.html")