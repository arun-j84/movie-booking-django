from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('signup/', views.signup, name='signup'),

    path('show/<int:show_id>/', views.seat_selection, name='seat_selection'),

    path('payment/<int:booking_id>/', views.payment, name='payment'), 

    path('success/', views.booking_success, name='booking_success'),
    path('history/', views.booking_history, name='booking_history'),
]


