# Load Testing - Merqedes Dealer

## Purpose
Load testing verifies that the application handles concurrent users and sustained traffic without degrading response times or failing. Useful for thesis “Testing” section and production sizing.

## Tools
- **locust** (Python): Write scenarios in Python, run from CLI or web UI.
- **Apache JMeter**: GUI/CLI, many protocols.
- **k6**: Script-based, good for CI.

## Example: Locust

1. Install: `pip install locust`
2. Create `locustfile.py` in project root:

```python
from locust import HttpUser, task, between

class MerqedesUser(HttpUser):
    wait_time = between(1, 3)

    @task(3)
    def list_cars(self):
        self.client.get("/api/cars/")

    @task(1)
    def car_detail(self):
        self.client.get("/api/cars/1/")

    @task(1)
    def home(self):
        self.client.get("/")
```

3. Run: `locust -f locustfile.py --host=http://localhost:8000`
4. Open http://localhost:8089, set number of users and spawn rate, start.
5. Observe RPS, response times, failures.

## What to measure
- **Throughput:** Requests per second (RPS).
- **Latency:** p50, p95, p99 response time.
- **Error rate:** % of non-2xx responses.
- **Concurrent users:** Max users before latency/errors exceed targets.

## Interpretation
- Compare endpoints (e.g. list vs detail vs export).
- Identify bottlenecks (DB queries, N+1, static/media).
- Use results to justify `select_related`/`prefetch_related`, caching (e.g. Redis), and scaling (more Gunicorn workers, DB tuning).

## Logging
User actions are stored in **ActivityLog** (login, view, upload, export, etc.). For load tests, you can query ActivityLog to correlate with traffic (e.g. count actions per minute). Ensure log level and table size are acceptable under load.
