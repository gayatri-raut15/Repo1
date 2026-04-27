from django.shortcuts import render,redirect
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from django.http import HttpResponse
from django.contrib.auth import authenticate, login, logout


# Create your views her
def register_form(request):
    template_name = 'auth_app/form.html'
    form = UserCreationForm()
    if request.method =='POST':
        form =UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return HttpResponse('Book registered')
    context = {'form': form}
    return render(request,template_name,context) 


def login_view(request):
    template_name = 'auth_app/login.html'
    if request.method == 'POST':
        username = request.POST['username']
        print(username)
        passw= request.POST['password']
        print(passw)
        user = authenticate(request, username=username, password = passw)
        print(user)
        if user :
            login(request,user)
            return redirect('show_Book_url')
    return render(request, template_name)


def logout_view(request):
    logout(request)
    return redirect('login_view_url')
    