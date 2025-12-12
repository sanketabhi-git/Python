from django.shortcuts import render
from django.http import HttpResponse

def fact(request):
    if request.method == "POST":
        num_str = request.POST.get('number')  # Get string value from form input named 'number'
        try:
            num = int(num_str) if num_str is not None else 0  # Convert to int, fallback 0 if None
        except ValueError:
            num = 0  # fallback if conversion fails

        result = 1
        for i in range(1, num + 1):
            result *= i  # Example operation; ensure num is int not None

        return HttpResponse(f"Result: {result}")

    return render(request, 'your_template.html')


def home(request):
    return render(request, 'home.html')
