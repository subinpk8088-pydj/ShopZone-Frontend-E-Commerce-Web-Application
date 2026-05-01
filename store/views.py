from django.shortcuts import render

def index(request):
    return render(request, 'store/index.html')

def product(request, id):
    return render(request, 'store/product.html', {'id': id})
def cart(request):
    return render(request, 'store/cart.html')

def checkout(request):
    return render(request, 'store/checkout.html')

def login_view(request):
    return render(request, 'store/login.html')

def signup(request):
    return render(request, 'store/signup.html')
