from django.urls import path
from . import views

urlpatterns = [
    path('pricing/', views.pricing_view, name='pricing'),
    path('upgrade/<str:plan_code>/', views.upgrade_plan, name='upgrade_plan'),
]
