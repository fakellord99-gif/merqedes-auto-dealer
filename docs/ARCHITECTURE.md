# Merqedes Dealer - Architecture

## Client–server interaction

```
┌─────────────┐     HTTP/HTTPS      ┌─────────────┐     ┌─────────────┐
│   Client    │ ◄─────────────────► │   Nginx     │ ──► │   Django    │
│  (Browser)  │                     │  (reverse   │     │  (Gunicorn) │
└─────────────┘                     │   proxy)    │     └──────┬──────┘
                                    └──────┬──────┘            │
                                           │ static/media      │
                                           ▼                   ▼
                                    ┌─────────────┐     ┌─────────────┐
                                    │   Static/   │     │ PostgreSQL  │
                                    │   Media     │     │  Database   │
                                    └─────────────┘     └─────────────┘
```

- **Client**: Browser or API client (e.g. SPA, mobile).
- **Nginx**: Terminates TLS, serves static/media, proxies to Gunicorn.
- **Django (Gunicorn)**: Application server; handles requests, business logic, ORM.
- **PostgreSQL**: Persistent data (users, cars, orders, etc.).
- **Static/Media**: Files on disk or object storage (e.g. S3).

## Layered architecture (in Django)

| Layer | Location | Responsibility |
|-------|----------|----------------|
| **Presentation** | Templates, static | HTML/CSS/JS, Bootstrap 5 |
| **Views/Controllers** | `*views.py`, `*api_views.py` | HTTP handling, request/response |
| **Services** | `*services.py` | Business logic, orchestration |
| **Repositories** | `*repositories.py` | Data access, queries (select_related, prefetch_related) |
| **Models** | `*models.py` | Domain entities, ORM mapping |
| **API** | DRF serializers, viewsets, routers | REST contract, validation |

- **OOP**: Encapsulation in models and services; abstraction via repositories; separation of concerns across layers.
- **Dependency injection**: Repositories and services are used by views; no hard-coded DB in views.

## Security

- **Authentication**: Django session (web) + JWT (API).
- **RBAC**: Role (Guest, Customer, Manager, Admin) + Django permissions.
- **CSRF**: Django middleware for forms; exempt API if using JWT only.
- **XSS**: Template escaping; safe headers.
- **Cookies**: `SESSION_COOKIE_SECURE`, `CSRF_COOKIE_SECURE` in production.
- **Sessions**: Server-side; secure session engine.

## Database

- **Tables**: User, UserProfile, Role, CarBrand, CarModel, CarCategory, Car, CarImage, CarSpecification, FavoriteCar, TestDriveBooking, Order, Payment, Document, Review, Notification, ActivityLog, ExportHistory (+ Django auth/contenttypes).
- **Relations**: ForeignKey, OneToOne (User–UserProfile), ManyToMany (Role–Permission, FavoriteCar user–car).
- **Indexes**: On foreign keys, status, dates, and composite (e.g. status+price).
- **Optimization**: `select_related` for FK chains, `prefetch_related` for reverse/M2M.
