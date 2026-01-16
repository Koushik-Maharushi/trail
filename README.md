# ARRIVO3 - Django Implementation

This is a Django implementation of the ARRIVIO React frontend application. It replicates the exact same functionality and design as the original React application.

## Features

- **Landing Page** with all sections:
  - Hero section with video background
  - Vision section
  - Community banner
  - Journey section
  - Who We Serve section
  - Pricing tiers section
  - Locations section

- **Search Page** with:
  - Search functionality
  - Price filters
  - Amenity filters (WiFi, Furnished, Parking)
  - Property listings grid

- **Property Details Page** with:
  - Property information
  - Amenities display
  - Booking and contact options

- **Authentication Pages**:
  - Login page
  - Signup page

- **Employers/Business Page** with:
  - Partnership information
  - How it works section
  - Lead capture form

## Setup Instructions

1. **Install Dependencies**:
   ```bash
   pip install django
   ```

2. **Run Migrations**:
   ```bash
   python manage.py migrate
   ```

3. **Create Sample Data** (optional):
   ```bash
   python manage.py create_sample_data
   ```

4. **Run Development Server**:
   ```bash
   python manage.py runserver
   ```

5. **Access the Application**:
   - Open your browser and go to: `http://127.0.0.1:8000/`

## Project Structure

```
ARRIVO3/
├── ARRIVO3/          # Main project settings
├── accounts/         # Authentication app
├── core/            # Core pages (landing, employers)
├── properties/      # Properties app (search, details)
├── templates/       # HTML templates
│   ├── base.html
│   ├── components/  # Reusable components
│   ├── core/        # Core page templates
│   ├── properties/  # Property page templates
│   └── accounts/    # Auth page templates
├── static/          # Static files (CSS, JS, images, videos)
└── media/           # User uploaded files

```

## URLs

- `/` - Landing page
- `/search/` - Search properties
- `/property/<id>/` - Property details
- `/login/` - Login page
- `/signup/` - Signup page
- `/business/` or `/employers/` - Employers page
- `/admin/` - Django admin panel

## Styling

The project uses Tailwind CSS via CDN to match the exact styling of the React application. All color schemes, fonts, and layouts are identical to the original.

## Database

The project uses SQLite by default. To use a different database, update the `DATABASES` setting in `ARRIVO3/settings.py`.

## Admin Panel

Access the Django admin panel at `/admin/` to manage properties, users, and other data. Create a superuser with:

```bash
python manage.py createsuperuser
```

## Notes

- All images and videos should be placed in the `static/images/` and `static/videos/` directories
- The project replicates the exact same design and functionality as the React version
- Tailwind CSS is loaded via CDN for styling
- All forms include CSRF protection
- Search and filtering functionality is fully implemented

