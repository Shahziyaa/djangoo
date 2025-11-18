from django.shortcuts import render

def home(request):
    if request.method == 'POST':
        favorite_color = request.POST.get('color')
        name = request.POST.get('name')
        return render(request, 'data.html', { 'color': favorite_color,'name': name })
    return render(request, 'home.html')
