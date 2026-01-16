from django.urls import path
from . import views

app_name = 'core'

urlpatterns = [
    path('', views.landing, name='landing'),
    path('business/', views.employers, name='employers'),
    path('employers/', views.employers, name='employers'),
]

