from django.urls import path
from . import views

urlpatterns = [
    path('orders/', views.view_orders, name='view_orders'),
    path('update-status/<int:order_id>/', views.update_order_status, name='update_status'),
]
