from django.shortcuts import render
from django.http import HttpResponse


def home(request):
    return render(request, "pages/home.html")

def about(request):
    return render(request, "pages/about.html")

def contact(request):
    return render(request, "pages/contact.html")

def demo(request):
    print(request.POST.get('name'))
    print(request.POST.get('email'))
    print(request.POST.get('company_name'))

    return HttpResponse("Thanks for the inquiry")

