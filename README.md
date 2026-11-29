# FastAPI + PostgreSQL

AppThrust application template. The container listens on port 8000.

## Local Docker check

```bash
docker build -t template-fastapi:local .
docker run --rm -p 8000:8000 template-fastapi:local
```

## Health check

`GET /healthz` returns `200 ok` (`text/plain`) without authentication or a database.
It remains available when `DATABASE_URL` is unset for the deployment smoke check.
