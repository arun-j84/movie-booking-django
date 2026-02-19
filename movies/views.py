from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import Movie, Show, Seat, Booking
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login

import qrcode
from io import BytesIO
from django.core.files import File


def home(request):

    query = request.GET.get('q')

    if query:
        movies = Movie.objects.filter(title__icontains=query)
    else:
        movies = Movie.objects.all()

    return render(request, 'home.html', {
        'movies': movies,
        'query': query
    })


@login_required
def seat_selection(request, show_id):

    show = Show.objects.get(id=show_id)
    seats = Seat.objects.filter(show=show)

    if request.method == "POST":

        selected_seats = request.POST.getlist('seats')

        seats_to_book = Seat.objects.filter(
            id__in=selected_seats,
            is_booked=False
        )

        booking = Booking.objects.create(
            user=request.user,
            show=show
        )

        booking.seats.set(seats_to_book)

        seats_to_book.update(is_booked=True)

        # ✅ Redirect inside POST
        return redirect('payment', booking_id=booking.id)

    return render(request, 'seat_selection.html', {
        'show': show,
        'seats': seats
    })


@login_required
def payment(request, booking_id):

    booking = Booking.objects.get(id=booking_id)

    total = booking.seats.count() * booking.show.price

    if request.method == "POST":

        data = f"Booking ID: {booking.booking_id} | User: {booking.user.username}"

        qr = qrcode.make(data)

        buffer = BytesIO()
        qr.save(buffer, format='PNG')

        booking.qr_code.save(
            f"{booking.booking_id}.png",
            File(buffer),
            save=True
        )

        return redirect('booking_success')

    return render(request, 'payment.html', {
        'booking': booking,
        'total': total
    })


@login_required
def booking_success(request):

    booking = Booking.objects.filter(user=request.user).last()

    return render(request, 'success.html', {
        'booking': booking
    })


@login_required
def booking_history(request):

    bookings = Booking.objects.filter(user=request.user)

    return render(request, 'history.html', {
        'bookings': bookings
    })


def signup(request):

    if request.method == "POST":

        form = UserCreationForm(request.POST)

        if form.is_valid():

            user = form.save()
            login(request, user)

            return redirect('home')

    else:
        form = UserCreationForm()

    return render(request, 'signup.html', {
        'form': form
    })




