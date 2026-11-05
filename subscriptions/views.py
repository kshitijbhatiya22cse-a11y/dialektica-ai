from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import SubscriptionPlan, UserSubscriptionRecord
from accounts.models import UserProfile

def pricing_view(request):
    plans = SubscriptionPlan.objects.all().order_by('order', 'price_monthly')
    current_plan_code = 'free'
    if request.user.is_authenticated:
        profile, _ = UserProfile.objects.get_or_create(user=request.user)
        current_plan_code = profile.tier.lower()

    context = {
        'plans': plans,
        'current_plan_code': current_plan_code,
    }
    return render(request, 'subscriptions/pricing.html', context)


@login_required
def upgrade_plan(request, plan_code):
    """Instant checkout / simulation flow to activate Pro or Enterprise tier."""
    plan = get_object_or_404(SubscriptionPlan, code=plan_code)
    profile, _ = UserProfile.objects.get_or_create(user=request.user)

    tier_map = {
        'free': 'FREE',
        'pro': 'PRO',
        'enterprise': 'ENTERPRISE'
    }

    new_tier = tier_map.get(plan_code, 'PRO')
    profile.tier = new_tier
    profile.save(update_fields=['tier'])

    UserSubscriptionRecord.objects.create(
        user=request.user,
        plan=plan,
        status='ACTIVE',
        is_active=True
    )

    messages.success(request, f"🎉 Subscription successfully upgraded to {plan.name}! Grandmaster personas and unlimited debates are now unlocked.")
    return redirect('dashboard')
