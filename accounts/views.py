from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .forms import SignUpForm
from library.models import Library
from wishlist.models import Wishlist
from orders.models import Order


def signup_view(request):
    if request.method == "POST":
        form = SignUpForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("login")
    else:
        form = SignUpForm()

    return render(request, "accounts/register.html", {"form": form})


@login_required
def profile_view(request):
    user = request.user

    owned_count = Library.objects.filter(user=user).count()
    wishlist_count = Wishlist.objects.filter(user=user).count()
    order_count = Order.objects.filter(user=user).count()

    return render(request, "accounts/profile.html", {
        "owned_count": owned_count,
        "wishlist_count": wishlist_count,
        "order_count": order_count,
    })
