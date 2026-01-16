from django.shortcuts import render, get_object_or_404
from django.db.models import Q
from .models import Property


def search(request):
    """Search page with filters"""
    properties = Property.objects.filter(verified=True)
    
    # Search query
    search_query = request.GET.get('q', '')
    if search_query:
        properties = properties.filter(
            Q(location__icontains=search_query) |
            Q(address__icontains=search_query) |
            Q(title__icontains=search_query)
        )
    
    # Price filters
    min_price = request.GET.get('min_price')
    max_price = request.GET.get('max_price')
    if min_price:
        properties = properties.filter(price__gte=min_price)
    if max_price:
        properties = properties.filter(price__lte=max_price)
    
    # Amenity filters
    if request.GET.get('furnished') == 'on':
        properties = properties.filter(furnished=True)
    if request.GET.get('parking') == 'on':
        properties = properties.filter(parking=True)
    if request.GET.get('wifi') == 'on':
        properties = properties.filter(wifi=True)
    
    context = {
        'properties': properties,
        'search_query': search_query,
    }
    return render(request, 'properties/search.html', context)


def property_details(request, id):
    """Property details page"""
    property_obj = get_object_or_404(Property, id=id, verified=True)
    context = {
        'property': property_obj,
    }
    return render(request, 'properties/property_details.html', context)
