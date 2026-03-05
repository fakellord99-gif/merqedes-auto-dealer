# PlantUML Diagrams – Merqedes Dealer

All diagrams use [PlantUML](https://plantuml.com/) syntax. Render with the PlantUML CLI, VS Code extension, or online server.

## Diagram index

| File | Type | Description |
|------|------|-------------|
| `database.puml` | ER / schema | Database tables and relationships |
| `class_domain.puml` | Class | Domain model classes and associations |
| `component.puml` | Component | Django apps and dependencies |
| `deployment.puml` | Deployment | Client, Nginx, Gunicorn, PostgreSQL, storage |
| `usecase.puml` | Use case | Actors (Guest, Customer, Manager, Admin) and use cases |
| `sequence_api.puml` | Sequence | API call flow (e.g. GET /api/cars/) |
| `sequence_login.puml` | Sequence | Login flow |
| `sequence_register.puml` | Sequence | Registration flow |
| `sequence_file_upload.puml` | Sequence | Document upload flow |

## Render to PNG/SVG

```bash
# Install PlantUML (Java required)
# e.g. chocolatey: choco install plantuml

# Render one diagram
plantuml docs/diagrams/class_domain.puml

# Render all in docs/diagrams
plantuml docs/diagrams/*.puml
```

Output is written next to each `.puml` file (e.g. `class_domain.png`, `class_domain.svg`).
