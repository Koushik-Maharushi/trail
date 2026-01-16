from django.shortcuts import render
from django.contrib import messages


def landing(request):
    """Landing page view"""
    return render(request, 'core/landing.html')


def employers(request):
    """Employers/Business page view"""
    if request.method == 'POST':
        company_name = request.POST.get('companyName', '').strip()
        contact_person = request.POST.get('contactPerson', '').strip()
        relocations_per_year = request.POST.get('relocationsPerYear', '').strip()
        email = request.POST.get('email', '').strip()
        
        # Validation
        if not company_name:
            messages.error(request, 'Company name is required.')
        elif not contact_person:
            messages.error(request, 'Contact person is required.')
        elif not email:
            messages.error(request, 'Email is required.')
        elif '@' not in email:
            messages.error(request, 'Email is invalid.')
        elif not relocations_per_year:
            messages.error(request, 'Number of relocations per year is required.')
        else:
            # Handle form submission (in real app, save to database or send email)
            messages.success(request, 'Thank you! We\'ll be in touch soon to discuss your partnership opportunities.')
            # In production, you would save this to a database or send an email
    
    return render(request, 'core/employers.html')
