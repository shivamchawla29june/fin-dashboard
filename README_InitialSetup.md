# Initial Setup Guide - App Skeleton

This guide documents the complete setup process for the app-skeleton, including all commands run, errors encountered, and their solutions.

## Prerequisites Installed
- Python 3.12.8 (via pyenv)
- Node.js 20.15.1
- PostgreSQL 16.8 (Homebrew)
- Redis (Homebrew)
- Pipenv

## Setup Process Step-by-Step

### 1. Python Dependencies Installation

#### Command:
```bash
cd /Users/shivamchawla/RisingTeam/app-skeleton
pipenv install --dev
```

#### Initial Error:
```
ERROR: No matching distribution found for cryptography==45.2.0
```

#### Solution:
- The initial Pipfile had specific versions that were incompatible
- Updated Pipfile to use wildcard versions (`"*"`) for most packages
- Removed specific version constraints that were causing conflicts

#### Successful Installation:
```bash
pipenv install --dev
# This created a virtual environment and installed all packages
```

### 2. Frontend Dependencies Installation

#### First Attempt:
```bash
cd frontend
npm install
```

#### Error Encountered:
```
npm error code ERESOLVE
npm error ERESOLVE could not resolve
npm error While resolving: react-plaid-link@3.6.1
npm error Found: react@19.1.1
npm error peer react@"^16.8.0 || ^17.0.0 || ^18.0.0" from react-plaid-link@3.6.1
```

#### Solution:
1. Removed incompatible packages (react-plaid-link)
2. Downgraded React from version 19 to 18:
   ```json
   "react": "^18.3.1",
   "react-dom": "^18.3.1",
   ```
3. Updated React types to match:
   ```json
   "@types/react": "^18.3.3",
   "@types/react-dom": "^18.3.0",
   ```

#### Successful Installation:
```bash
rm -rf node_modules package-lock.json
npm install
```

### 3. Environment Configuration

#### Created `.env.local` for backend:
```bash
# Location: backend/.env.local
SECRET_KEY=django-insecure-dev-key-change-this-in-production
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1,0.0.0.0
DATABASE_URL=postgresql://postgres:postgres@localhost:5432/skeleton_app
REDIS_URL=redis://localhost:6379
CORS_ALLOWED_ORIGINS=http://localhost:5173,http://127.0.0.1:5173
```

#### Created `.env` for frontend:
```bash
# Location: frontend/.env
VITE_API_URL=http://localhost:8000
VITE_APP_NAME=Skeleton App
VITE_APP_ENV=development
```

### 4. Database Setup

#### Check PostgreSQL and Redis:
```bash
psql --version
# Output: psql (PostgreSQL) 16.8 (Homebrew)

brew services list | grep -E "postgresql|redis"
# Both services were running
```

#### Create Database:
```bash
createdb skeleton_app
```

### 5. Django Migrations

#### First Attempt:
```bash
pipenv run python backend/manage.py makemigrations
```

#### Error 1 - Missing Module:
```
ModuleNotFoundError: No module named 'dotenv'
```

#### Solution:
- The manage.py file was looking for python-dotenv which wasn't installed
- Added python-dotenv to Pipfile and reinstalled

#### Error 2 - Settings Import Error:
```
NameError: name 'REST_FRAMEWORK' is not defined
File: backend/config/environments/local.py, line 133
```

#### Solution:
- Fixed local.py to properly import settings:
```python
from config.settings import *  # noqa
# Then use REST_FRAMEWORK that's already defined
REST_FRAMEWORK['DEFAULT_RENDERER_CLASSES'] = [...]
```

#### Error 3 - Missing django-environ:
```
ModuleNotFoundError: No module named 'environ'
```

#### Solution:
- Added django-environ to Pipfile:
```toml
[packages]
django-environ = "*"
```
- Reinstalled packages:
```bash
pipenv install
```

#### Error 4 - Database Connection Error:
```
django.db.utils.ProgrammingError: invalid dsn: invalid connection option "charset"
```

#### Solution:
- Removed invalid PostgreSQL option from settings.py:
```python
# Before (incorrect for PostgreSQL):
'OPTIONS': {
    'charset': 'utf8',
},

# After (removed OPTIONS entirely for PostgreSQL)
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': env('DB_NAME', default='skeleton_app'),
        'USER': env('DB_USER', default='postgres'),
        'PASSWORD': env('DB_PASSWORD', default='postgres'),
        'HOST': env('DB_HOST', default='localhost'),
        'PORT': env('DB_PORT', default='5432'),
    }
}
```

#### Successful Migration:
```bash
pipenv run python backend/manage.py makemigrations
# Output: No changes detected

pipenv run python backend/manage.py migrate
# Output: Applied all migrations successfully
```

### 6. Fix Static Files Warning

#### Warning:
```
WARNINGS:
?: (staticfiles.W004) The directory '/Users/shivamchawla/RisingTeam/app-skeleton/backend/static' in the STATICFILES_DIRS setting does not exist.
```

#### Solution:
```bash
mkdir -p /Users/shivamchawla/RisingTeam/app-skeleton/backend/static
```

### 7. Starting Development Servers

#### Backend Server:
```bash
pipenv run python backend/manage.py runserver
# Runs on http://localhost:8000
```

#### Frontend Server:
```bash
cd frontend
npm run dev
# Runs on http://localhost:3000
```

#### Note about ports:
- Frontend configured to run on port 3000 (not 5173 as initially expected)
- This is set in `frontend/vite.config.ts`:
```javascript
server: {
    port: 3000,
    proxy: {
      '/api': {
        target: 'http://localhost:8000',
        changeOrigin: true,
      },
    },
  },
```

## Common Issues and Solutions

### Issue 1: Pipenv Lock Failures
**Error**: `ERROR: Failed to lock Pipfile.lock!`

**Solution**:
- Use wildcard versions (`"*"`) instead of specific versions
- Run `pipenv lock --clear` if lock file is corrupted

### Issue 2: Node Version Warning
**Warning**: `You are using Node.js 20.15.1. Vite requires Node.js version 20.19+ or 22.12+`

**Solution**:
- The warning can be ignored as the app still runs
- To fix: upgrade Node.js using nvm or brew

### Issue 3: React Version Conflicts
**Error**: Peer dependency conflicts with React 19

**Solution**:
- Stick to React 18 for better compatibility
- Update all React-related packages to compatible versions

### Issue 4: PostgreSQL Connection Issues
**Error**: `invalid dsn: invalid connection option`

**Solution**:
- PostgreSQL doesn't support 'charset' in OPTIONS
- Remove any MySQL-specific options from database configuration

### Issue 5: Missing Python Modules
**Error**: `ModuleNotFoundError` for various packages

**Solution**:
- Ensure all required packages are in Pipfile
- Run `pipenv install` after adding new packages
- Key packages often missed:
  - django-environ
  - python-dotenv
  - drf-yasg

## Verification Commands

After setup, verify everything is working:

```bash
# Check Django configuration
pipenv run python backend/manage.py check

# Test database connection
pipenv run python backend/manage.py dbshell

# Check installed packages
pipenv run pip list

# Frontend packages
cd frontend && npm list --depth=0
```

## Quick Start Summary

For a fresh setup on a new machine:

```bash
# 1. Clone and enter directory
cd app-skeleton

# 2. Install Python dependencies
pipenv install --dev

# 3. Install frontend dependencies
cd frontend
npm install
cd ..

# 4. Set up environment files
cp backend/.env.local.example backend/.env.local  # Edit with your settings
cp frontend/.env.example frontend/.env            # Edit with your settings

# 5. Create database
createdb skeleton_app

# 6. Run migrations
pipenv run python backend/manage.py migrate

# 7. Create static directory
mkdir -p backend/static

# 8. Create superuser (optional)
pipenv run python backend/manage.py createsuperuser

# 9. Start servers (in separate terminals)
pipenv run python backend/manage.py runserver  # Backend on :8000
cd frontend && npm run dev                      # Frontend on :3000
```

## Using the Makefile

Alternatively, many of these commands are available through the Makefile:

```bash
make setup        # Install dependencies and run migrations
make run         # Start both servers
make test        # Run tests
make lint        # Run linters
```

## Final Notes

- Always use Pipenv for Python package management (not pip directly)
- The project uses environment-specific settings (local.py imports from settings.py)
- Frontend runs on port 3000, backend on port 8000
- API calls from frontend are proxied through Vite to the backend
- Both servers support hot-reload for development

## Troubleshooting Checklist

If something isn't working:

1. ✅ Are PostgreSQL and Redis running? (`brew services list`)
2. ✅ Is the database created? (`createdb skeleton_app`)
3. ✅ Are all Python packages installed? (`pipenv install --dev`)
4. ✅ Are all Node packages installed? (`cd frontend && npm install`)
5. ✅ Are environment files configured? (`.env.local` and `.env`)
6. ✅ Have migrations been run? (`pipenv run python backend/manage.py migrate`)
7. ✅ Are both servers running? (Check both terminal windows)
8. ✅ Check browser console for frontend errors
9. ✅ Check terminal for backend errors
10. ✅ Verify URLs: Frontend http://localhost:3000, Backend http://localhost:8000