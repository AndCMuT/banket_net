from django.shortcuts import render, redirect
from .models import Hall, Booking
from .forms import RegisterForm, BookingForm
from django.contrib.auth.decorators import login_required


@login_required
def index(request):
    halls = Hall.objects.all()

    context = {
        'halls': halls
    }

    return render(request, 'index.html', context)

def register(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('login')

    else:
        form = RegisterForm()

    return render(request, 'register.html', {'form': form})

@login_required
def cabinet(request):
    bookings = Booking.objects.filter(user=request.user)

    return render(request, 'cabinet.html', {'bookings': bookings})

@login_required
def create_booking(request):
    if request.method == 'POST':
        form = BookingForm(request.POST)

        if form.is_valid():
            booking = form.save(commit=False)
            booking.user = request.user
            booking.save()

            return redirect('cabinet')
    else:
        form = BookingForm()
    return render(request, 'create_booking.html', {'form': form})