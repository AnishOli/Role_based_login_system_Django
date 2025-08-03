from django.shortcuts import render, redirect
from .forms import SignUpForm, LoginForm
from django.contrib.auth import authenticate,login

# Create your views here.
def index(request):
    return render(request, 'account/index.html')

def register_view(request):
    msg = None
    if request.method == 'POST':
        form = SignUpForm(request.POST)
        if form.is_valid():
            user = form.save()
            msg = 'user created successfully'
            return redirect('login_view')
        else:
            msg = 'form is not valid'

    else:
        form = SignUpForm()
    context = {'form':form,'msg':msg}
    return render(request,'account/register.html',context)

def loginpage(request):
    form = LoginForm(request.POST or None)
    msg = None
    if request.method == 'POST':
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(username = username, password = password)
            if user is not None and user.is_admin:
                login(request,user)
                return redirect('adminpage')
            elif user is not None and user.is_employee:
                login(request,user)
                return redirect('employee')
            elif user is not None and user.is_customer:
                login(request,user)
                return redirect('customer')
            else:
                msg = 'Invalid credentials'
        else:
            msg = "error validating form"
    context={'form':form,'msg':msg}

    return render(request, 'account/login.html',context)

def home(request):
    return render(request, 'account/home.html')

def admin(request):
    return render(request, 'account/admin.html')

def customer(request):
    return render(request, 'account/customer.html')

def employee(request):
    return render(request, 'account/employee.html')