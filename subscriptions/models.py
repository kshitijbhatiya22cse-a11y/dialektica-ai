from django.db import models
from django.contrib.auth.models import User

class SubscriptionPlan(models.Model):
    name = models.CharField(max_length=50)
    code = models.CharField(max_length=20, unique=True)
    price_monthly = models.IntegerField(default=0)
    badge = models.CharField(max_length=50, blank=True)
    description = models.CharField(max_length=255)
    debates_per_day = models.IntegerField(default=5)
    can_create_custom_topics = models.BooleanField(default=False)
    can_access_grandmasters = models.BooleanField(default=False)
    can_export_pdf_reports = models.BooleanField(default=False)
    fallacy_deep_audit = models.BooleanField(default=False)
    features_list = models.JSONField(default=list)
    order = models.IntegerField(default=0)

    class Meta:
        ordering = ['order', 'price_monthly']

    def __str__(self):
        return f"{self.name} - ${self.price_monthly}/mo"


class UserSubscriptionRecord(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='subscription_records')
    plan = models.ForeignKey(SubscriptionPlan, on_delete=models.CASCADE)
    status = models.CharField(max_length=20, default='ACTIVE')
    started_at = models.DateTimeField(auto_now_add=True)
    renews_at = models.DateTimeField(null=True, blank=True)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.user.username} -> {self.plan.name} ({self.status})"
