from django.core.management.base import BaseCommand
from properties.models import Property


class Command(BaseCommand):
    help = 'Creates sample property data'

    def handle(self, *args, **options):
        properties_data = [
            {
                'title': 'Cozy Studio in Berlin Mitte',
                'price': 850,
                'location': 'Berlin Mitte, Berlin',
                'address': 'Friedrichstraße 123, 10117 Berlin',
                'description': 'Beautiful, move-in ready apartment in the heart of Berlin Mitte. Fully furnished with modern amenities, natural light, and indoor plants. Perfect for professionals relocating to Germany.',
                'verified': True,
                'wifi': True,
                'furnished': True,
                'parking': True,
                'latitude': 52.52,
                'longitude': 13.405,
            },
            {
                'title': 'Modern Apartment in Kreuzberg',
                'price': 720,
                'location': 'Kreuzberg, Berlin',
                'address': 'Oranienstraße 45, 10969 Berlin',
                'description': 'Stylish apartment in vibrant Kreuzberg neighborhood. Close to cafes, restaurants, and public transport.',
                'verified': True,
                'wifi': True,
                'furnished': True,
                'parking': False,
                'latitude': 52.50,
                'longitude': 13.40,
            },
            {
                'title': 'Spacious Room in Prenzlauer Berg',
                'price': 950,
                'location': 'Prenzlauer Berg, Berlin',
                'address': 'Kastanienallee 12, 10435 Berlin',
                'description': 'Large, bright room in a shared apartment. Perfect for students and young professionals.',
                'verified': True,
                'wifi': True,
                'furnished': True,
                'parking': True,
                'latitude': 52.54,
                'longitude': 13.41,
            },
            {
                'title': 'Affordable Studio in Neukölln',
                'price': 680,
                'location': 'Neukölln, Berlin',
                'address': 'Sonnenallee 78, 12045 Berlin',
                'description': 'Budget-friendly studio apartment in up-and-coming Neukölln. Great value for money.',
                'verified': True,
                'wifi': True,
                'furnished': True,
                'parking': False,
                'latitude': 52.48,
                'longitude': 13.44,
            },
            {
                'title': 'Luxury Apartment in Charlottenburg',
                'price': 920,
                'location': 'Charlottenburg, Berlin',
                'address': 'Kurfürstendamm 120, 10711 Berlin',
                'description': 'Elegant apartment in prestigious Charlottenburg. High-end finishes and premium location.',
                'verified': True,
                'wifi': True,
                'furnished': True,
                'parking': True,
                'latitude': 52.50,
                'longitude': 13.30,
            },
            {
                'title': 'Trendy Loft in Friedrichshain',
                'price': 780,
                'location': 'Friedrichshain, Berlin',
                'address': 'Warschauer Straße 34, 10243 Berlin',
                'description': 'Modern loft-style apartment in trendy Friedrichshain. Close to nightlife and cultural venues.',
                'verified': True,
                'wifi': True,
                'furnished': True,
                'parking': False,
                'latitude': 52.51,
                'longitude': 13.45,
            },
        ]

        for prop_data in properties_data:
            property_obj, created = Property.objects.get_or_create(
                title=prop_data['title'],
                defaults=prop_data
            )
            if created:
                self.stdout.write(
                    self.style.SUCCESS(f'Successfully created property: {property_obj.title}')
                )
            else:
                self.stdout.write(
                    self.style.WARNING(f'Property already exists: {property_obj.title}')
                )

        self.stdout.write(
            self.style.SUCCESS(f'\nTotal properties: {Property.objects.count()}')
        )

