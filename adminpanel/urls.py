from django.urls import path
from .views import admin_dashboard, application_detail

urlpatterns = [
    path('admin-dashboard/', admin_dashboard, name='admin_dashboard'),
    path('application/<int:pk>/', application_detail, name='application_detail'),
]