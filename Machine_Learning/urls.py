from django.urls import path
from . import views

urlpatterns = [
    path('burnout/', views.burnout_prediction, name='burnout_prediction'),
]
