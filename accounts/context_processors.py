from .models import UserProfile

def user_profile_context(request):
    """Provides user profile and subscription status to all templates."""
    if request.user.is_authenticated:
        profile, _ = UserProfile.objects.get_or_create(user=request.user)
        return {
            'user_profile': profile,
            'is_pro_user': profile.is_pro,
        }
    return {
        'user_profile': None,
        'is_pro_user': False,
    }
