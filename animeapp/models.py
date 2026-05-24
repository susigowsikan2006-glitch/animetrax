from django.db import models
from django.contrib.auth.models import User

class AnimeItem(models.Model):
    CONTENT_TYPES = [
        ('ANIME', 'Anime Series'),
        ('MANGA', 'Manga Comic'),
        ('MANHWA', 'Manhwa Webtoon'),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE)
    title = models.CharField(max_length=255)
    current_episode = models.IntegerField(default=1)
    content_type = models.CharField(max_length=10, choices=CONTENT_TYPES, default='ANIME')
    notes = models.TextField(blank=True, null=True)
    # Puthu Image Field Layer (default placeholder option kooda)
    poster = models.ImageField(upload_to='anime_posters/', blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title