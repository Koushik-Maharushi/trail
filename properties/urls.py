from django.urls import path
from . import views

app_name = 'properties'

urlpatterns = [
    path('search/', views.search, name='search'),
    path('property/<int:id>/', views.property_details, name='property_details'),
]

