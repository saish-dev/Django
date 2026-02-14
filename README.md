# Enterprise Django Backend

Production-grade Django 5.x backend with modular monolith architecture, strict type safety, and enterprise-level observability.

## Features

- ✅ **Django 5.x** with Python 3.12
- ✅ **Django REST Framework** for API development
- ✅ **PostgreSQL** database with UUIDv7 primary keys
- ✅ **JWT Authentication** via SimpleJWT
- ✅ **API Key Authentication** for service-to-service communication
- ✅ **OAuth2/OIDC** compatibility
- ✅ **Celery** for background tasks with Redis broker
- ✅ **Structured JSON logging** for observability
- ✅ **Full type hints** with mypy strict mode
- ✅ **Comprehensive testing** with pytest
- ✅ **Docker & docker-compose** for containerization
- ✅ **Pre-commit hooks** for code quality

## Architecture

Modular monolith with strict internal layering:

```
Views → Services → Repositories → Models
```

- **Views**: Orchestrate requests (no business logic)
- **Services**: Contain business logic
- **Repositories**: Encapsulate database queries
- **Models**: Define data persistence

## Project Structure

```
project/
├── config/              # Django settings and configuration
│   ├── settings/       # Environment-specific settings
│   ├── urls.py         # Root URL configuration
│   ├── wsgi.py         # WSGI entry point
│   └── asgi.py         # ASGI entry point
├── apps/               # Business domain applications
│   ├── users/         # User management
│   ├── auth/          # Authentication services
│   ├── common/        # Shared app utilities
│   └── billing/       # Example domain app
├── shared/             # Cross-cutting concerns
│   ├── models/        # Base models
│   ├── exceptions/    # Custom exceptions
│   ├── middleware/    # Custom middleware
│   ├── permissions/   # Base permissions
│   └── utils/         # Utility functions
├── celery_app/        # Celery configuration
├── tests/             # Integration tests
└── manage.py
```

## Quick Start

### Using Docker (Recommended)

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd Django
   ```

2. **Copy environment file**
   ```bash
   cp .env.example .env
   ```

3. **Start all services**
   ```bash
   docker compose up --build
   ```

4. **Create superuser**
   ```bash
   docker compose exec django python manage.py createsuperuser
   ```

5. **Access the application**
   - API: http://localhost:8000/api/
   - Admin: http://localhost:8000/admin/
   - API Docs: http://localhost:8000/api/docs/
   - Health Check: http://localhost:8000/api/health/

### Local Development

1. **Create virtual environment**
   ```bash
   python3.12 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

2. **Install dependencies**
   ```bash
   make install-dev
   ```

3. **Set up environment variables**
   ```bash
   cp .env.example .env
   # Edit .env with your configuration
   ```

4. **Run migrations**
   ```bash
   make migrate
   ```

5. **Create superuser**
   ```bash
   make createsuperuser
   ```

6. **Run development server**
   ```bash
   make runserver
   ```

## Development

### Code Quality

This project enforces strict code quality standards:

```bash
# Format code
make format

# Check formatting
make format-check

# Run linter
make lint

# Run type checker
make mypy

# Run all checks
make check-all
```

### Testing

```bash
# Run all tests
make test

# Run with coverage
make test-cov

# Run specific test
pytest apps/users/tests/test_user_service.py -v
```

### Database Migrations

```bash
# Create migrations
python manage.py makemigrations

# Apply migrations
make migrate

# Rollback migration
python manage.py migrate <app_name> <migration_name>
```

### Celery Tasks

```bash
# Run Celery worker
celery -A celery_app worker -l info

# Run Celery beat
celery -A celery_app beat -l info

# Monitor tasks
celery -A celery_app flower
```

## API Documentation

Interactive API documentation is available at:
- **Swagger UI**: http://localhost:8000/api/docs/
- **OpenAPI Schema**: http://localhost:8000/api/schema/

### Authentication

#### JWT Authentication

```bash
# Obtain token
curl -X POST http://localhost:8000/api/auth/token/ \
  -H "Content-Type: application/json" \
  -d '{"email": "user@example.com", "password": "password"}'

# Use token
curl http://localhost:8000/api/v1/users/ \
  -H "Authorization: Bearer <access_token>"
```

#### API Key Authentication

```bash
# Use API key
curl http://localhost:8000/api/v1/users/ \
  -H "Authorization: ApiKey <api_key>"
```

## Environment Variables

Key environment variables (see `.env.example` for full list):

- `DJANGO_SETTINGS_MODULE`: Django settings module
- `SECRET_KEY`: Django secret key
- `DEBUG`: Debug mode (True/False)
- `DATABASE_URL`: PostgreSQL connection string
- `REDIS_URL`: Redis connection string
- `CELERY_BROKER_URL`: Celery broker URL
- `JWT_ACCESS_TOKEN_LIFETIME`: JWT access token lifetime (minutes)

## Docker Services

The docker-compose setup includes:

- **db**: PostgreSQL 16
- **redis**: Redis 7
- **django**: Django application
- **celery-worker**: Celery worker for background tasks
- **celery-beat**: Celery beat for periodic tasks

## Production Deployment

1. **Build production image**
   ```bash
   docker build --target production -t enterprise-django:latest .
   ```

2. **Set production environment variables**
   ```bash
   export DJANGO_SETTINGS_MODULE=config.settings.production
   export SECRET_KEY=<your-secret-key>
   export DEBUG=False
   # ... other production variables
   ```

3. **Run migrations**
   ```bash
   python manage.py migrate
   ```

4. **Collect static files**
   ```bash
   python manage.py collectstatic --noinput
   ```

5. **Start with Gunicorn**
   ```bash
   gunicorn config.wsgi:application --bind 0.0.0.0:8000 --workers 4
   ```

## Code Quality Tools

- **Black**: Code formatting
- **isort**: Import sorting
- **Ruff**: Fast Python linter
- **mypy**: Static type checking (strict mode)
- **pytest**: Testing framework
- **pre-commit**: Git hooks for code quality

## Contributing

1. Create a feature branch
2. Make your changes
3. Run `make check-all` to ensure code quality
4. Submit a pull request

## License

[Your License Here]

## Support

For issues and questions, please open an issue on GitHub.
