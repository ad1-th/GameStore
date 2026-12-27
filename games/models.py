from django.db import models
from datetime import date

# Create your models here.


class Game(models.Model):

    CATEGORY_CHOICES = [
        ('casual', 'Casual'),
        ('multiplayer', 'Multiplayer'),
        ('action', 'Action'),
        ('story', 'Story Mode'),
        ('free', 'Free to Play'),
        ('racing', 'Racing'),
    ]

    title = models.CharField(max_length=200)
    description = models.TextField()
    price = models.DecimalField(max_digits=6, decimal_places=2, null=True, blank=True)
    is_trending = models.BooleanField(default=False, help_text="Paid games only")
    is_free = models.BooleanField(default=False, help_text="Free-to-play games only")
    is_upcoming = models.BooleanField(default=False, help_text="Not released yet")
    
    cover_image = models.ImageField(upload_to='game_covers/', default='game_covers/default.jpg')
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES)
    release_date = models.DateField(default=date.today)

    def __str__(self):
        return self.title


    download_file = models.FileField(
        upload_to="game_files/",
        blank=True,
        null=True
    )
