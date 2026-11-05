from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('new/', views.new_debate, name='new_debate'),
    path('arena/<int:session_id>/', views.arena, name='arena'),
    path('arena/<int:session_id>/submit/', views.submit_speech, name='submit_speech'),
    path('colosseum/<int:session_id>/', views.spectator_colosseum, name='spectator_colosseum'),
    path('colosseum/<int:session_id>/step/', views.step_spectator_round, name='step_spectator_round'),
    path('debate/<int:session_id>/', views.debate_detail, name='debate_detail'),
    path('community/', views.community_arena, name='community_arena'),
    path('debate/<int:session_id>/upvote/', views.upvote_debate, name='upvote_debate'),
]
