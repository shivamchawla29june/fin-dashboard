#!/usr/bin/env python3
"""
Setup script for the Financial App
This script helps set up the development environment for the financial application.
"""

import os
import subprocess
import sys
from pathlib import Path

def run_command(command, cwd=None):
    """Run a command and return the result"""
    try:
        result = subprocess.run(
            command, 
            shell=True, 
            cwd=cwd, 
            check=True, 
            capture_output=True, 
            text=True
        )
        print(f"✅ {command}")
        return result
    except subprocess.CalledProcessError as e:
        print(f"❌ {command}")
        print(f"Error: {e.stderr}")
        return None

def check_requirements():
    """Check if required tools are installed"""
    print("🔍 Checking requirements...")
    
    # Check Python
    try:
        python_version = subprocess.check_output([sys.executable, "--version"], text=True).strip()
        print(f"✅ Python: {python_version}")
    except:
        print("❌ Python not found")
        return False
    
    # Check Node.js
    try:
        node_version = subprocess.check_output(["node", "--version"], text=True).strip()
        print(f"✅ Node.js: {node_version}")
    except:
        print("❌ Node.js not found")
        return False
    
    # Check pipenv
    try:
        pipenv_version = subprocess.check_output(["pipenv", "--version"], text=True).strip()
        print(f"✅ Pipenv: {pipenv_version}")
    except:
        print("❌ Pipenv not found. Installing...")
        run_command("pip install pipenv")
    
    return True

def setup_backend():
    """Set up the backend environment"""
    print("\n🔧 Setting up backend...")
    
    backend_dir = Path("backend")
    if not backend_dir.exists():
        print("❌ Backend directory not found")
        return False
    
    # Install Python dependencies
    print("Installing Python dependencies...")
    result = run_command("pipenv install", cwd=backend_dir)
    if not result:
        return False
    
    # Create .env file if it doesn't exist
    env_file = backend_dir / ".env"
    if not env_file.exists():
        print("Creating .env file...")
        env_content = """DEBUG=True
DJANGO_ENVIRONMENT=local
SECRET_KEY=django-insecure-5zq26*)p5&v39u-$yawf#-e#)bnw28+@zeek_lv!f-pl3lw$ym
DB_NAME=financial_app
DB_USER=postgres
DB_PASSWORD=postgres
DB_HOST=localhost
DB_PORT=5432
REDIS_URL=redis://localhost:6379/1
PLAID_CLIENT_ID=your_plaid_client_id
PLAID_SECRET=your_plaid_secret
"""
        env_file.write_text(env_content)
        print("✅ Created .env file")
    
    # Run migrations
    print("Running database migrations...")
    result = run_command("pipenv run python manage.py makemigrations", cwd=backend_dir)
    if result:
        result = run_command("pipenv run python manage.py migrate", cwd=backend_dir)
        if result:
            print("✅ Database migrations completed")
        else:
            print("❌ Database migrations failed")
            return False
    else:
        print("❌ Failed to create migrations")
        return False
    
    # Create default categories
    print("Creating default categories...")
    result = run_command("pipenv run python manage.py create_default_categories", cwd=backend_dir)
    if result:
        print("✅ Default categories created")
    else:
        print("⚠️  Failed to create default categories (this is optional)")
    
    return True

def setup_frontend():
    """Set up the frontend environment"""
    print("\n🔧 Setting up frontend...")
    
    frontend_dir = Path("frontend")
    if not frontend_dir.exists():
        print("❌ Frontend directory not found")
        return False
    
    # Install Node.js dependencies
    print("Installing Node.js dependencies...")
    result = run_command("npm install", cwd=frontend_dir)
    if not result:
        return False
    
    print("✅ Frontend dependencies installed")
    return True

def create_superuser():
    """Create a Django superuser"""
    print("\n👤 Creating superuser...")
    
    backend_dir = Path("backend")
    if not backend_dir.exists():
        return False
    
    print("Please create a superuser account:")
    result = run_command("pipenv run python manage.py createsuperuser", cwd=backend_dir)
    if result:
        print("✅ Superuser created")
        return True
    else:
        print("⚠️  Failed to create superuser (you can do this manually later)")
        return False

def main():
    """Main setup function"""
    print("🚀 Financial App Setup")
    print("=" * 50)
    
    # Check requirements
    if not check_requirements():
        print("\n❌ Requirements check failed. Please install missing tools.")
        sys.exit(1)
    
    # Setup backend
    if not setup_backend():
        print("\n❌ Backend setup failed.")
        sys.exit(1)
    
    # Setup frontend
    if not setup_frontend():
        print("\n❌ Frontend setup failed.")
        sys.exit(1)
    
    # Create superuser
    create_superuser()
    
    print("\n🎉 Setup completed successfully!")
    print("\nNext steps:")
    print("1. Update your .env file with your database and Plaid credentials")
    print("2. Start the backend: cd backend && pipenv run python manage.py runserver")
    print("3. Start the frontend: cd frontend && npm run dev")
    print("4. Visit http://localhost:5173 to see your financial app!")
    print("\nFor detailed instructions, see README_FinancialApp.md")

if __name__ == "__main__":
    main()
