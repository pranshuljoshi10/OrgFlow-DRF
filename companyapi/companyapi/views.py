from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login


def home_page(request):

    if request.method == "POST":

        username = request.POST.get("username")
        password = request.POST.get("password")

        print("Username =", username)
        print("Password =", password)

        user = authenticate(
            request,
            username=username,
            password=password
        )

        print("User =", user)

        if user is not None:
            login(request, user)

            return redirect('/dashboard/')

    return render(request, 'index.html')


def forgot_password_page(request):

    success = False

    if request.method == "POST":
        success = True

    return render(
        request,
        'forgot_password.html',
        {'success': success}
    )


def contact_admin(request):
    return render(request, 'contact_admin.html')


def dashboard(request):
    return render(request, 'dashboard.html')