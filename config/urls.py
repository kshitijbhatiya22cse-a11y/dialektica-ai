from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('debates.urls')),
    path('account/', include('accounts.urls')),
    path('billing/', include('subscriptions.urls')),
]
