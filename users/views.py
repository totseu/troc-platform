from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from .models import Profile

# =========================
# INSCRIPTION
# =========================
def register(request):
    if request.method == "POST":

        username = request.POST['username']
        password = request.POST['password']
        email = request.POST['email']

        first_name = request.POST['first_name']
        last_name = request.POST['last_name']

        phone = request.POST['phone']
        city = request.POST['city']
        address = request.POST['address']
        birth_date = request.POST['birth_date']
        role = request.POST['role']

        user = User.objects.create_user(
            username=username,
            password=password,
            email=email
        )

        Profile.objects.create(
            user=user,
            first_name=first_name,
            last_name=last_name,
            phone=phone,
            city=city,
            address=address,
            birth_date=birth_date,
            role=role
        )

        return redirect('login')

    return render(request, 'users/register.html')


# =========================
# CONNEXION
# =========================
from django.contrib.auth import authenticate, login
from django.shortcuts import render, redirect
from .models import Profile


def login_view(request):
    if request.method == "POST":

        username = request.POST['username']
        password = request.POST['password']

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)

            profile = Profile.objects.get(user=user)

            if profile.role == "buyer":
                return redirect("buyer_dashboard")

            else:
                return redirect("seller_dashboard")

    return render(request, "users/login.html")


# =========================
# DECONNEXION
# =========================
def logout_view(request):
    logout(request)
    return redirect('login')