from django.shortcuts import render

def customer_menu(request):
    return render(request, 'customer_menu.html')

def admin_dashboard(request):
    return render(request, 'admin_dashboard.html')
