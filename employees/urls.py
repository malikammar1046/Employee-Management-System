from django.urls import path
from . import views

app_name = 'employees'  

urlpatterns = [
    path('', views.dashboard, name='dashboard'),   
    path('home/', views.home, name='home'),
    path('employees/', views.employee_list, name='employee_list'),
    path('employees/add/', views.employee_create, name='employee_create'),
    path('employees/edit/<int:pk>/', views.employee_update, name='employee_update'),
    path('employees/delete/<int:pk>/', views.employee_delete, name='employee_delete'),
    
    path('services/', views.services, name='services'),
    path('contact/', views.contact, name='contact'),
]
