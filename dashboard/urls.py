from django.urls import path
from .views import customer_menu, admin_dashboard

urlpatterns = [
    path('', customer_menu, name='customer_menu'),
    path('dashboard/', admin_dashboard, name='admin_dashboard'),
]
