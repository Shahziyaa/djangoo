from django.shortcuts import render

def students(request):
    students = [
        {'name': 'Aisha', 'grade': 85, 'passed': True},
        {'name': 'Ravi', 'grade': 59, 'passed': False},
        {'name': 'Meera', 'grade': 91, 'passed': True},
    ]

    
    return render(request, 'students.html', {'students': students})
def about(request):

    return render(request, 'about.html')