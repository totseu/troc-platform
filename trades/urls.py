from django.urls import path
from . import views

urlpatterns = [
    path('', views.trade_list, name='trade_list'),
    path('create/<int:item_id>/', views.create_trade, name='create_trade'),
]