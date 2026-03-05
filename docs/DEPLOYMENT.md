# Deployment on the server

This section describes the physical architecture of the Merqedes Dealer system in a production environment. The deployment is illustrated by a **UML deployment diagram** (`docs/diagrams/deployment.puml`), which shows nodes, the placement of components on them, and connections between nodes.

## What the diagram displays

### Nodes

1. **Client** — The user’s workstation or device. The only component placed here is the **browser**, which sends HTTPS/HTTP requests and receives responses.

2. **Web Server** — A host running **Nginx**. It acts as a reverse proxy, terminates TLS (HTTPS), and serves static and media files. The configuration artifact `nginx.conf` defines proxy rules and paths for `/static/` and `/media/`.

3. **Web Application** — The application server host. It runs **Gunicorn** as the WSGI server and the **Django application** (entry point `config.wsgi`). This node executes the business logic, sessions, and API.

4. **Database** — The database server host. It runs **PostgreSQL** and stores the application data in the `merqedes_dealer` schema (users, cars, orders, documents, etc.).

5. **File Storage** — Storage for files (can be local volumes or a separate storage host). It holds:
   - **Static files** (`/staticfiles/`) — CSS, JS, images collected by `collectstatic`.
   - **Media files** (`/media/`) — User uploads: documents, avatars, car images, export outputs.

### Connections between nodes

| From       | To           | Protocol / port | Purpose |
|-----------|--------------|------------------|---------|
| Client    | Web Server   | HTTPS (443) / HTTP (80) | User requests and responses |
| Web Server| Web Application | HTTP (8000)   | Proxying to Gunicorn |
| Web Server| File Storage | File system      | Serving static and media via Nginx alias |
| Web Application | Database | TCP (5432)    | Database access via Django ORM (psycopg2) |
| Web Application | File Storage | Read/Write   | `collectstatic`, uploads, export files |

### Placement of components

- **Client node:** Browser (user agent).
- **Web Server node:** Nginx process and `nginx.conf` (reverse proxy and static/media routes).
- **Web Application node:** Gunicorn process and Django application (WSGI application).
- **Database node:** PostgreSQL server and the `merqedes_dealer` database (schema/tables).
- **File Storage node:** Static root and media root artifacts.

## UML deployment diagram

The deployment diagram is defined in PlantUML format:

**File:** `docs/diagrams/deployment.puml`

To generate an image (e.g. for the report):

```bash
plantuml docs/diagrams/deployment.puml
```

This produces `deployment.png` (and optionally `deployment.svg`) next to the `.puml` file. Use the generated image in the “Deployment on the server” section to illustrate the physical architecture of the system in production.
