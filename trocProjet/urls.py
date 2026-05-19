
from django.contrib import admin
from django.urls import path, include
from core.views import home

urlpatterns = [
    path('', home, name='home'), 
    path('admin/', admin.site.urls),
    path('items/', include('items.urls')),
    path('trades/', include('trades.urls')),
    path('users/', include('users.urls')),
    path('', include('core.urls')), 
]
