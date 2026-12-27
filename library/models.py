from django.db import models
from django.contrib.auth.models import User
from games.models import Game


# Create your models here.


class Library(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="library")
    game = models.ForeignKey(Game, on_delete=models.CASCADE)
    added_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('user', 'game')      #user cannot own same game twice

    def __str__(self):
        return f"{self.user.username} owns {self.game.title}"

