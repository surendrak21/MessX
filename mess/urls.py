from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),

    path('login/', views.login_view, name='login'),
    path('register/', views.register_view, name='register'),
    path('logout/', views.logout_view, name='logout'),

    # Booking
    path('booking/', views.booking_redirect, name='booking'),
    path('booking/lunch/', views.lunch_booking_view, name='booking_lunch'),
    path('booking/dinner/', views.dinner_booking_view, name='booking_dinner'),
]
