from django.shortcuts import render,redirect
from django.contrib.auth import authenticate,login,logout
from .forms import *
# Create your views here.

def register(request):
    a=Register_form()
    if request.method=='POST':
        a=Register_form(request.POST)
        if a.is_valid():
            rec=a.save(commit=False)
            rec.set_password(a.cleaned_data.get('password'))
            rec.save()
            a=Register_form()
    return render(request,'register.html',{'data':a})

def login_(request):
    a=Login_form()
    if request.method=='POST':
        a=Login_form(request.POST)
        if a.is_valid():
            a=authenticate(username=a.cleaned_data['username'],password=a.cleaned_data['password'])
            if a:
                login(request,a)
                return redirect('book_list')
    return render(request,'login_.html',{'data':a})

def logout_(request):
    logout(request)
    return redirect('login_') 