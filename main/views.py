from django.shortcuts import render, redirect
from .models import Hall
from .forms import RegisterForm

# Create your views here.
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
            return redirect('index')

    else:
        form = RegisterForm()

    return render(request, 'register.html', {'form': form})