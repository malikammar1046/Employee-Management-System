from django.urls import path
from . import views

urlpatterns = [
    path('', views.payroll_list, name='payroll_list'),
    path('generate/', views.payroll_generate, name='payroll_generate'),
]
