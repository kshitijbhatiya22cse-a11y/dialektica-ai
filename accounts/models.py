from django.db import models
from django.contrib.auth.models import User
from django.db.models.signals import post_save
from django.dispatch import receiver
from django.utils import timezone

class UserProfile(models.Model):
    TIER_CHOICES = [
        ('FREE', 'Free Sparring Tier'),
        ('PRO', 'Pro Master Tier'),
        ('ENTERPRISE', 'Socrates Elite Tier'),
    ]

    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    tier = models.CharField(max_length=20, choices=TIER_CHOICES, default='FREE')
    elo_rating = models.IntegerField(default=1200)
    debates_count = models.IntegerField(default=0)
    wins = models.IntegerField(default=0)
    losses = models.IntegerField(default=0)
    draws = models.IntegerField(default=0)
    daily_debates_used = models.IntegerField(default=0)
    last_debate_date = models.DateField(null=True, blank=True)
    bio = models.CharField(max_length=255, default="Aspiring dialectician sharpening rhetorical wits.")
    avatar_emoji = models.CharField(max_length=10, default="⚔️")

    def __str__(self):
        return f"{self.user.username} ({self.tier}) - Elo: {self.elo_rating}"

    @property
    def win_rate(self):
        if self.debates_count == 0:
            return 0
        return round((self.wins / self.debates_count) * 100, 1)

    @property
    def is_pro(self):
        return self.tier in ['PRO', 'ENTERPRISE']

    def can_debate_today(self):
        today = timezone.now().date()
        if self.last_debate_date != today:
            self.daily_debates_used = 0
            self.last_debate_date = today
            self.save(update_fields=['daily_debates_used', 'last_debate_date'])
        
        if self.is_pro:
            return True
        return self.daily_debates_used < 5  # 5 debates per day for free users

    def record_debate_completion(self, outcome):
        """outcome can be 'WIN', 'LOSS', 'DRAW'"""
        self.debates_count += 1
        self.daily_debates_used += 1
        self.last_debate_date = timezone.now().date()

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
