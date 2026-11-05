from django.contrib import admin
from .models import SubscriptionPlan, UserSubscriptionRecord

@admin.register(SubscriptionPlan)
class SubscriptionPlanAdmin(admin.ModelAdmin):
    list_display = ('name', 'code', 'price_monthly', 'badge', 'debates_per_day', 'can_access_grandmasters')
    list_filter = ('can_access_grandmasters', 'can_create_custom_topics')

@admin.register(UserSubscriptionRecord)
class UserSubscriptionRecordAdmin(admin.ModelAdmin):
    list_display = ('user', 'plan', 'status', 'is_active', 'started_at')
    list_filter = ('status', 'is_active')
