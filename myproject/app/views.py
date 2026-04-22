from django.shortcuts import render, redirect
from .forms import ContactForm
from .models import Contact
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout

# Create your views here.

def index(request):
    return render(request,'app/index.html')

def about(request):
    return render(request,'app/about.html')

def contact(request):
    if request.method == "POST":
        form = ContactForm(request.POST)

        if form.is_valid():
            form.save()   # THIS LINE SAVES TO DATABASE
            return render(request, 'app/contact.html', {
                'form': ContactForm(),
                'success': True
            })

    else:
        form = ContactForm()

    return render(request, 'app/contact.html', {'form': form}) 

def messages(request):
    data = Contact.objects.all().order_by('-created_at')  # latest first
    return render(request, 'app/messages.html', {'data': data})
from django.contrib.auth.decorators import login_required

@login_required
def messages(request):
    data = Contact.objects.all().order_by('-created_at')
    return render(request, 'app/messages.html', {'data': data})

def register(request):
    if request.method == "POST":
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')

        if User.objects.filter(username=username).exists():
            return render(request, 'app/register.html', {'error': 'Username already exists'})

        user = User.objects.create_user(username=username, email=email, password=password)
        user.save()

        return redirect('login')

    return render(request, 'app/register.html')


def login_view(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect('home')   # or '/'
        else:
            return render(request, 'app/login.html', {'error': 'Invalid credentials'})

    return render(request, 'app/login.html')


def logout_view(request):
    logout(request)
    return redirect('login')


from django.http import JsonResponse
from .forms import ContactForm

def contact(request):
    if request.method == "POST":
        form = ContactForm(request.POST)

        if form.is_valid():
            form.save()
            return JsonResponse({'status': 'success'})

        else:
            return JsonResponse({
                'status': 'error',
                'errors': form.errors
            })

    form = ContactForm()
    return render(request, 'app/contact.html', {'form': form})