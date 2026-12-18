
from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('rooms/', views.rooms, name='rooms'),
    path('customers/', views.customers, name='customers'),
    path('bookings/', views.bookings, name='bookings'),
    path('add-room/', views.add_room, name='add_room'),
]
