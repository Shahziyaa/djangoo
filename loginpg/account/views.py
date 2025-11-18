
from django.shortcuts import render
from .forms import LoginForm

def login_view(request):
    if request.method == "POST":
        form = LoginForm(request.POST)
        if form.is_valid():
            email = form.cleaned_data["email"]
            return render(request, "thankyou.html", {"email": email})
    else:
        form = LoginForm()

    return render(request, "login.html", {"form": form})
