# App Skeleton

A modern full-stack application skeleton with Django backend and React frontend, following the same structure as the RisingTeam kit application.

## Tech Stack

### Backend
- **Django 4.2+** - Python web framework
- **Django REST Framework** - API development
- **PostgreSQL** - Primary database
- **Redis** - Caching
- **Celery** - Background task processing (optional)

### Frontend
- **React 18** - UI library
- **TypeScript** - Type safety
- **Vite** - Build tool
- **Material-UI** - Component library
- **React Router** - Navigation
- **TanStack Query** - Server state management
- **Axios** - HTTP client

## Project Structure

```
app-skeleton/
├── backend/                 # Django backend
│   ├── config/              # Project configuration
│   │   └── environments/    # Environment-specific settings
│   ├── core/                # Core app with basic functionality
│   ├── utils/               # Shared utilities
│   ├── manage.py            # Django management script
│   ├── constants.py         # Global constants
│   ├── gunicorn.conf.py     # Gunicorn configuration
│   ├── setup.cfg            # Python tools configuration
│   └── pyproject.toml       # Python project configuration
├── frontend/                # React frontend
│   ├── src/
│   │   ├── components/      # Reusable UI components
│   │   ├── domains/         # Feature-based modules
│   │   ├── services/        # API services
│   │   ├── hooks/           # Custom React hooks
│   │   └── utils/           # Utility functions
│   └── public/
├── Pipfile                  # Python dependencies
├── Pipfile.lock             # Locked Python dependencies
├── Procfile                 # Deployment process definitions
├── docker-compose.yml       # Docker configuration
└── Makefile                 # Development commands
```

## Getting Started

### Prerequisites

- Python 3.12+
- Node.js 20+
- PostgreSQL 14+
- Redis
- Pipenv (install with `pip install pipenv`)

### Quick Setup

1. **Clone the repository**
   ```bash
   cd app-skeleton
   ```

2. **Set up environment variables**
   ```bash
   # Backend
   cp backend/.env.local backend/.env.local
   # Edit backend/.env.local with your configurations

   # Frontend
   cp frontend/.env.example frontend/.env
   # Edit frontend/.env with your configurations
   ```

3. **Install dependencies and set up the project**
   ```bash
   make setup
   ```

4. **Create a superuser**
   ```bash
   make superuser
   ```

5. **Run the development servers**
   ```bash
   make run
   ```

   The application will be available at:
   - Frontend: http://localhost:5173
   - Backend API: http://localhost:8000
   - API Documentation: http://localhost:8000/api/docs/

### Using Docker

1. **Start all services**
   ```bash
   make docker-up
   ```

2. **View logs**
   ```bash
   make docker-logs
   ```

3. **Stop services**
   ```bash
   make docker-down
   ```

## Development

### Available Commands

```bash
make help              # Show all available commands
make install           # Install all dependencies
make run              # Run both backend and frontend
make migrate          # Run database migrations
make test             # Run all tests
make lint             # Run linters
make format           # Format code
```

### Backend Development

```bash
pipenv run python backend/manage.py runserver
```

Or use the Makefile:
```bash
make run-backend
```

### Frontend Development

```bash
cd frontend
npm run dev
```

## API Documentation

The API documentation is automatically generated and available at:
- Swagger UI: http://localhost:8000/api/docs/
- ReDoc: http://localhost:8000/api/redoc/

## Configuration

### Environment Variables

#### Backend (.env.local)
```env
# Django
SECRET_KEY=your-secret-key
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1

# Database
DATABASE_URL=postgresql://user:password@localhost:5432/skeleton_app

# Redis
REDIS_URL=redis://localhost:6379

# Email (Optional)
EMAIL_HOST=smtp.gmail.com
EMAIL_PORT=587
EMAIL_HOST_USER=your-email
EMAIL_HOST_PASSWORD=your-password

# Sentry (Optional)
SENTRY_DSN=your-sentry-dsn
```

#### Frontend (.env)
```env
VITE_API_URL=http://localhost:8000
VITE_APP_NAME=Skeleton App
VITE_APP_ENV=development
```

## Testing

### Run all tests
```bash
make test
```

### Backend tests only
```bash
make test-backend
```

### Frontend tests only
```bash
make test-frontend
```

## Adding New Features

### Creating a new Django app
```bash
pipenv run python backend/manage.py startapp yourapp
```

Then add it to `LOCAL_APPS` in `backend/config/settings.py`.

### Creating new frontend domains
Create a new folder under `frontend/src/domains/YourDomain/` with:
- `components/` - Domain-specific components
- `pages/` - Domain pages
- `hooks/` - Domain-specific hooks
- `services/` - Domain API services

## Deployment

### Using Docker

1. Build production images:
   ```bash
   docker-compose -f docker-compose.prod.yml build
   ```

2. Deploy to your cloud provider (AWS, DigitalOcean, Heroku, etc.)

### Manual Deployment

1. Backend:
   - Set up PostgreSQL and Redis
   - Configure environment variables
   - Run migrations
   - Collect static files
   - Deploy with Gunicorn

2. Frontend:
   - Build production bundle: `npm run build`
   - Deploy to CDN or static hosting

## Project Conventions

- **Backend**: Follow Django best practices, use Django REST Framework for APIs
- **Frontend**: Use functional components with hooks, TypeScript for type safety
- **Git**: Use conventional commits (feat:, fix:, docs:, etc.)
- **Testing**: Write tests for critical functionality
- **Code Style**: Use Black for Python, Prettier for JavaScript/TypeScript

## License

This project is licensed under the MIT License.

## Support

For issues and questions, please create an issue in the repository.