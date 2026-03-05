# Merqedes Dealer - Project Folder Structure

```
d:\Kyrsach\
├── config/                 # Django project settings
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   ├── api_urls.py         # REST API routes
│   ├── web_urls.py         # Template (web) routes
│   ├── wsgi.py
│   └── asgi.py
├── apps/
│   ├── __init__.py
│   ├── core/               # ActivityLog, shared services
│   │   ├── __init__.py
│   │   ├── models.py
│   │   ├── services.py
│   │   ├── admin.py
│   │   ├── apps.py
│   │   ├── tests.py
│   │   └── migrations/
│   ├── accounts/           # User, UserProfile, Role, auth
│   │   ├── __init__.py
│   │   ├── models.py
│   │   ├── serializers.py
│   │   ├── api_views.py
│   │   ├── views.py
│   │   ├── forms.py
│   │   ├── repositories.py
│   │   ├── services.py
│   │   ├── admin.py
│   │   ├── apps.py
│   │   ├── tests.py
│   │   ├── migrations/
│   │   └── management/commands/create_roles.py
│   ├── cars/               # CarBrand, CarModel, Car, CarImage, etc.
│   │   ├── __init__.py
│   │   ├── models.py
│   │   ├── serializers.py
│   │   ├── api_views.py
│   │   ├── views.py
│   │   ├── forms.py
│   │   ├── repositories.py
│   │   ├── admin.py
│   │   ├── apps.py
│   │   ├── tests.py
│   │   └── migrations/
│   ├── bookings/           # TestDriveBooking
│   │   ├── __init__.py
│   │   ├── models.py
│   │   ├── serializers.py
│   │   ├── api_views.py
│   │   ├── views.py
│   │   ├── forms.py
│   │   ├── repositories.py
│   │   ├── admin.py
│   │   ├── apps.py
│   │   ├── tests.py
│   │   └── migrations/
│   ├── orders/             # Order, Payment
│   │   ├── __init__.py
│   │   ├── models.py
│   │   ├── serializers.py
│   │   ├── api_views.py
│   │   ├── views.py
│   │   ├── repositories.py
│   │   ├── admin.py
│   │   ├── apps.py
│   │   ├── tests.py
│   │   └── migrations/
│   ├── documents/          # Document upload
│   │   ├── __init__.py
│   │   ├── models.py
│   │   ├── serializers.py
│   │   ├── api_views.py
│   │   ├── views.py
│   │   ├── forms.py
│   │   ├── services.py
│   │   ├── repositories.py
│   │   ├── admin.py
│   │   ├── apps.py
│   │   ├── tests.py
│   │   └── migrations/
│   ├── reviews/            # Review
│   │   ├── __init__.py
│   │   ├── models.py
│   │   ├── serializers.py
│   │   ├── api_views.py
│   │   ├── views.py
│   │   ├── forms.py
│   │   ├── repositories.py
│   │   ├── admin.py
│   │   ├── apps.py
│   │   ├── tests.py
│   │   └── migrations/
│   ├── notifications/      # Notification
│   │   ├── __init__.py
│   │   ├── models.py
│   │   ├── serializers.py
│   │   ├── api_views.py
│   │   ├── views.py
│   │   ├── repositories.py
│   │   ├── admin.py
│   │   ├── apps.py
│   │   ├── tests.py
│   │   └── migrations/
│   └── exports/            # ExportHistory, Excel/Word/PDF
│       ├── __init__.py
│       ├── models.py
│       ├── api_views.py
│       ├── views.py
│       ├── services.py
│       ├── admin.py
│       ├── apps.py
│       ├── tests.py
│       └── migrations/
├── templates/              # Django templates (Bootstrap 5)
│   ├── base.html
│   ├── dashboard.html
│   ├── accounts/
│   ├── cars/
│   ├── bookings/
│   ├── orders/
│   ├── documents/
│   ├── exports/
│   ├── reviews/
│   └── notifications/
├── deploy/
│   └── nginx.conf
├── docs/
│   ├── ARCHITECTURE.md
│   ├── API_EXAMPLES.md
│   ├── WIREFRAMES.md
│   ├── PROJECT_STRUCTURE.md
│   ├── LOAD_TESTING.md
│   └── diagrams/           # PlantUML
│       ├── database.puml
│       ├── deployment.puml
│       ├── sequence_login.puml
│       ├── sequence_register.puml
│       ├── sequence_file_upload.puml
│       └── sequence_api.puml
├── manage.py
├── requirements.txt
├── Dockerfile
├── docker-compose.yml
├── pytest.ini
├── conftest.py
├── .env.example
└── README.md
```
