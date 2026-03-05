# Merqedes Dealer - Page Wireframe Descriptions

## Home
- **URL:** `/`
- **Content:** Same as Car catalog – hero area optional; main content is grid of car cards (image, brand/model, year, mileage, price, “Details” and “Book test drive” buttons). Top: navbar (Merqedes Dealer, Cars, Dashboard, Login/Register). Filter bar: brand, category, min/max price, search. Pagination at bottom.
- **Wireframe:** Header | Filter row (dropdowns + search + button) | 3-column card grid (repeat) | Pagination.

## Car catalog
- **URL:** `/cars/`
- **Content:** Filter form + grid of car cards. Each card: image or placeholder, title (Brand Model), meta (year, mileage, color), price, links (Details, Book test drive).
- **Wireframe:** Same as Home.

## Car details
- **URL:** `/cars/<id>/`
- **Content:** Breadcrumb (Cars → Brand Model). Left: image carousel or single image. Right: title, VIN, year, mileage, price, status badge, description, “Book test drive” button. Below: specifications table.
- **Wireframe:** [Image area] [Title, price, CTA] | [Specs table].

## Login
- **URL:** `/accounts/login/`
- **Content:** Centered card: title “Login”, email field, password field, Submit, link to Register.
- **Wireframe:** Centered single column, one form card.

## Registration
- **URL:** `/accounts/register/`
- **Content:** Centered card: email, first name, last name, phone, password, confirm password, Submit, link to Login.
- **Wireframe:** Centered single column, one form card.

## User dashboard
- **URL:** `/dashboard/`
- **Content:** Welcome message (email). Grid of shortcut cards: My bookings, My orders, Documents, Export, Browse cars. Each card: icon, title, short description, link.
- **Wireframe:** Title | 2–3 row grid of cards (icon + text + link).

## Booking test drive
- **URL:** `/cars/<car_id>/book-test-drive/`
- **Content:** Title “Book a test drive”, optional car name. Form: preferred date (date picker), preferred time, notes (textarea). Submit, Cancel.
- **Wireframe:** Title | Form (date, time, notes) | Buttons.

## Upload documents
- **URL:** `/documents/upload/`
- **Content:** Title “Upload document”. Form: document type (dropdown), file input, description. Submit, Cancel. Note: “Allowed: PDF, images. Max 10 MB.”
- **Wireframe:** Title | Form (type, file, description) | Buttons | Hint text.

## My documents
- **URL:** `/documents/`
- **Content:** Title “My documents”, “Upload new” button. Table: Type, File (link), Size, Date.
- **Wireframe:** Title | Button | Table.

## Admin dashboard
- **URL:** `/admin/`
- **Content:** Django admin: login, then model list (Users, Cars, Orders, Bookings, Documents, etc.). Standard admin layout.
- **Wireframe:** Sidebar (model list) | Main content (list/change form).

## Export reports
- **URL:** `/export/`
- **Content:** Title “Export reports”. Short description. Form: Export type (Car list / My orders), Format (Excel, Word, PDF). Download button.
- **Wireframe:** Title | Text | Form (type, format) | Button.

---

All pages share: navbar (brand, Cars, Dashboard when logged in, Login/Register or user email + Logout), main content area, footer (e.g. “© Merqedes Dealer. Academic project.”). Print-friendly: hide navbar, buttons, footer via `.no-print` and `@media print`.
