from django.shortcuts import render, redirect
from .forms import CreateAccount
from django.contrib.auth.decorators import login_required

# Create your views here.

def register(request):
    if request.method == "POST":
        form = CreateAccount(request.POST)
        if form.is_valid():
            form.save()
            return redirect("login")
    else:
        form = CreateAccount()
        
    return render(request, 'register.html', {'form': form})

@login_required
def dashboard(request):
    return render(request, "dashboard.html")