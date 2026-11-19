from django.shortcuts import render

def home(request):
    return render(request, "myfirstapp/home.html", {"nom": "Azerit"})