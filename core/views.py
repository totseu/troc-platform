from django.shortcuts import render


from django.shortcuts import render

def home(request):
    return render(request, "home.html")

def buyer_dashboard(request):
    return render(request, "dashboard/buyer_dashboard.html")

def seller_dashboard(request):
    return render(request, "dashboard/seller_dashboard.html")

