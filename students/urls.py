# students/urls.py
from django.urls import path
from . import views

urlpatterns = [
    path('', views.student_login, name='login'), # Set login as default
    path('dashboard/', views.student_dashboard, name='student_dashboard'),
    path('logout/', views.student_logout, name='logout'),
]