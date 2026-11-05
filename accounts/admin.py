from django.contrib import admin
from .models import UserProfile

@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'elo_rating', 'debates_count', 'wins', 'losses', 'draws', 'win_rate')
    search_fields = ('user__username', 'user__email')
