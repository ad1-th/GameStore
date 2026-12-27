from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from .models import Library
# Create your views here.


@login_required
def library_view(request):
    owned_games = Library.objects.filter(user=request.user).select_related('game')
    return render(request, "library/library.html", {"owned_games": owned_games})