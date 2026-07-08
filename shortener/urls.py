from django.urls import path
from . import views

urlpatterns = [
    path('', views.displayHome, name='home'),
    path('<str:shortened_url>/', views.redirect_url, name='shortened'),
]