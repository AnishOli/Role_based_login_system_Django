from django.urls import path
from . import views


urlpatterns = [
    path('', views.index, name='index'),
    path('login/', views.loginpage, name='loginpage'),
    path('register/', views.register_view, name='register'),
    path('home',views.home,name='home'),
    path('adminpage',views.admin,name='adminpage'),
    path('customer',views.customer,name='customer'),
    path('employee',views.employee,name='employee'),
    
]