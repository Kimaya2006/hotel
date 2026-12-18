
from django.shortcuts import render, redirect
from .models import Room, Customer, Booking


def home(request):
    context = {
        'total_rooms': Room.objects.count(),
        'total_customers': Customer.objects.count(),
        'total_bookings': Booking.objects.count(),
    }
    return render(request, 'home.html', context)


def rooms(request):
    room_data = Room.objects.all()
    return render(request, 'rooms.html', {'rooms': room_data})


def customers(request):
    customer_data = Customer.objects.all()
    return render(request, 'customers.html', {'customers': customer_data})


def bookings(request):
    booking_data = Booking.objects.all()
    return render(request, 'bookings.html', {'bookings': booking_data})


def add_room(request):
    if request.method == 'POST':
        Room.objects.create(
            room_number=request.POST.get('room_number'),
            room_type=request.POST.get('room_type'),
            price=request.POST.get('price')
        )
        return redirect('rooms')

    return render(request, 'add_room.html')
