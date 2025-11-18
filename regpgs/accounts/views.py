from django.shortcuts import render
from .forms import RegistrationForm

def register(request):
    message = ""
    if request.method == "POST":
        form = RegistrationForm(request.POST)
        if form.is_valid():
            message = f"Thanks for registering, {form.cleaned_data['full_name']}"
            form = RegistrationForm()  # reset the form
    else:
        form = RegistrationForm()
    return render(request, "register.html", {"form": form, "message": message})
