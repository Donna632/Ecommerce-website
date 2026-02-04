from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),          # 🔴 THIS LINE WAS MISSING
    path('collections/', views.collections, name='collections'),
]
