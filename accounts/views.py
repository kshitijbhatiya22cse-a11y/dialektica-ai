from django.shortcuts import render, redirect
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_POST
from django.contrib import messages
from .models import UserProfile
from debates.models import DebateSession

def register_view(request):
    if request.user.is_authenticated:
        return redirect('dashboard')

    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            # Ensure profile exists
            UserProfile.objects.get_or_create(user=user)
            login(request, user)
            messages.success(request, f"Welcome to Dialektica AI, {user.username}! Your dialectical arena is ready.")
            return redirect('dashboard')
        else:
            for error in form.errors.values():
                messages.error(request, error)
    else:
        form = UserCreationForm()

    return render(request, 'accounts/register.html', {'form': form})


def login_view(request):
    if request.user.is_authenticated:
        return redirect('dashboard')

    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            messages.success(request, f"Welcome back, {user.username}!")
            return redirect(request.GET.get('next') or 'dashboard')
        else:
            messages.error(request, "Invalid username or password.")
    else:
        form = AuthenticationForm()

    return render(request, 'accounts/login.html', {'form': form})


@require_POST
def logout_view(request):
    logout(request)
    messages.info(request, "You have been logged out of Dialektica AI.")
    return redirect('home')


@login_required
def dashboard(request):
    profile, _ = UserProfile.objects.get_or_create(user=request.user)
    my_debates = DebateSession.objects.filter(user=request.user).order_by('-created_at')[:10]

    # Calculate Elo progress bracket
    elo = profile.elo_rating
    if elo < 1100:
        rank_title = "Apprentice Dialectician"
        rank_badge = "bg-slate-500/20 text-slate-400 border-slate-500/30"
    elif elo < 1300:
        rank_title = "Rhetorical Sparrer"
        rank_badge = "bg-blue-500/20 text-blue-400 border-blue-500/30"
    elif elo < 1500:
        rank_title = "Dialectic Knight"
        rank_badge = "bg-purple-500/20 text-purple-400 border-purple-500/30"
    elif elo < 1800:
        rank_title = "Philosopher Grandmaster"
        rank_badge = "bg-amber-500/20 text-amber-400 border-amber-500/30"
    else:
        rank_title = "Socrates Sovereign"
        rank_badge = "bg-emerald-500/20 text-emerald-400 border-emerald-500/30"

    context = {
        'profile': profile,
        'my_debates': my_debates,
        'rank_title': rank_title,
        'rank_badge': rank_badge,
        'daily_remaining': "Unlimited",
    }
    return render(request, 'accounts/profile.html', context)
