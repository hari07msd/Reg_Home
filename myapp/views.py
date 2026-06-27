from django.shortcuts import render, redirect
from .forms import RegistrationForm
from django.contrib.auth.hashers import make_password


def home(request):
    return render(request, 'home.html')


def about(request):
    return render(request, 'about.html')


def contact(request):
    return render(request, 'contact.html')


def login(request):
    return render(request, 'login.html')


def register(request):

    if request.method == "POST":

        form = RegistrationForm(request.POST)

        if form.is_valid():

            user = form.save(commit=False)

            user.password = make_password(
                form.cleaned_data['password']
            )

            user.save()

            return redirect('/login/')

    else:
        form = RegistrationForm()

    return render(
        request,
        'register.html',
        {'form': form}
    )