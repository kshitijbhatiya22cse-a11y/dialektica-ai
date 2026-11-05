from django.db import models
from django.contrib.auth.models import User
from django.db.models.signals import post_save
from django.dispatch import receiver
from django.utils import timezone

class UserProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    elo_rating = models.IntegerField(default=1200)
    debates_count = models.IntegerField(default=0)
    wins = models.IntegerField(default=0)
    losses = models.IntegerField(default=0)
    draws = models.IntegerField(default=0)
    bio = models.CharField(max_length=255, default="Aspiring dialectician sharpening rhetorical wits.")
    avatar_emoji = models.CharField(max_length=10, default="⚔️")

    def __str__(self):
        return f"{self.user.username} - Elo: {self.elo_rating}"

    @property
    def win_rate(self):
        if self.debates_count == 0:
            return 0
        return round((self.wins / self.debates_count) * 100, 1)

    def can_debate_today(self):
        """Always True - completely unlimited debates for all users."""
        return True

    def record_debate_completion(self, outcome):
        """outcome can be 'WIN', 'LOSS', 'DRAW'"""
        self.debates_count += 1

        if outcome == 'WIN':
            self.wins += 1
            self.elo_rating += 25
        elif outcome == 'LOSS':
            self.losses += 1
            self.elo_rating = max(800, self.elo_rating - 18)
        else:
            self.draws += 1
            self.elo_rating += 3
        
        self.save()


@receiver(post_save, sender=User)
def create_or_update_user_profile(sender, instance, created, **kwargs):
    if created:
        UserProfile.objects.create(user=instance)
    else:
        if hasattr(instance, 'profile'):
            instance.profile.save()
