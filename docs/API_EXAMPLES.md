# Merqedes Dealer - API Examples

Base URL: `http://localhost:8000/api/`

## Authentication

### Register
```http
POST /api/auth/register/
Content-Type: application/json

{
  "email": "customer@example.com",
  "password": "securepass123",
  "password_confirm": "securepass123",
  "first_name": "John",
  "last_name": "Doe",
  "phone": "+1234567890"
}
```
**Response (201):**
```json
{
  "id": 1,
  "email": "customer@example.com",
  "first_name": "John",
  "last_name": "Doe",
  "phone": "+1234567890",
  "role": {"id": 2, "name": "customer", "display_name": "Customer"},
  "profile": {"avatar": null, "address": "", "date_of_birth": null, "created_at": "...", "updated_at": "..."},
  "is_staff": false
}
```

### Login (JWT)
```http
POST /api/auth/login/
Content-Type: application/json

{
  "email": "customer@example.com",
  "password": "securepass123"
}
```
**Response (200):**
```json
{
  "access": "eyJ0eXAiOiJKV1QiLCJhbGc...",
  "refresh": "eyJ0eXAiOiJKV1QiLCJhbGc...",
  "user": {
    "id": 1,
    "email": "customer@example.com",
    "first_name": "John",
    "last_name": "Doe",
    "role": {"id": 2, "name": "customer", "display_name": "Customer"},
    "profile": {...},
    "is_staff": false
  }
}
```

Use `Authorization: Bearer <access>` for protected endpoints.

---

## Cars

### List cars (paginated, filterable)
```http
GET /api/cars/?brand=1&category=1&min_price=10000&max_price=100000&year_min=2020&search=E-Class
```
**Response (200):**
```json
{
  "count": 42,
  "next": "http://localhost:8000/api/cars/?page=2",
  "previous": null,
  "results": [
    {
      "id": 1,
      "vin": "WDD1234567890123",
      "year": 2022,
      "price": "55000.00",
      "mileage": 5000,
      "color": "Black",
      "status": "available",
      "car_model": {
        "id": 1,
        "name": "E-Class",
        "brand": {"id": 1, "name": "Mercedes", "country": "Germany"},
        "category": {"id": 1, "name": "Sedan", "slug": "sedan"}
      },
      "primary_image": "http://localhost:8000/media/cars/example.jpg"
    }
  ]
}
```

### Car detail
```http
GET /api/cars/1/
```
**Response (200):** Full car with images, specifications, `is_favorite`.

---

## Test drive booking
```http
POST /api/test-drive/
Authorization: Bearer <access>
Content-Type: application/json

{
  "car": 1,
  "preferred_date": "2025-04-15",
  "preferred_time": "10:00:00",
  "notes": "Morning slot preferred"
}
```
**Response (201):** TestDriveBooking object.

---

## Orders
```http
GET /api/orders/
Authorization: Bearer <access>
```
**Response (200):** Paginated list of user's orders.

```http
POST /api/orders/
Authorization: Bearer <access>
Content-Type: application/json

{
  "car": 1,
  "total_amount": "55000.00",
  "delivery_address": "123 Main St",
  "notes": ""
}
```

---

## Documents (upload)
```http
POST /api/documents/
Authorization: Bearer <access>
Content-Type: multipart/form-data

file: <binary>
doc_type: driver_license | purchase_document | other
description: Optional text
```
**Response (201):** Document object with `id`, `file`, `file_size`, etc.

---

## Favorites
```http
GET /api/favorites/
POST /api/favorites/
Content-Type: application/json
{"car_id": 1}
DELETE /api/favorites/1/
```

---

## Notifications
```http
GET /api/notifications/?unread=true
POST /api/notifications/1/read/
```

---

## Export
```http
POST /api/export/
Authorization: Bearer <access>
Content-Type: application/json

{
  "format": "excel",
  "export_type": "cars"
}
```
**Response:** File download (Excel/Word/PDF).

---

## OpenAPI (Swagger)
- Schema: `GET /api/schema/`
- Swagger UI: `GET /api/docs/`
