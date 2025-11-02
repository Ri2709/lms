#!/usr/bin/env python3
"""
Setup script for Library Management System
"""

import os
import sys
import subprocess

def run_command(command):
    """Run a command and handle errors"""
    try:
        result = subprocess.run(command, shell=True, check=True, capture_output=True, text=True)
        print(f"✓ {command}")
        return result.stdout
    except subprocess.CalledProcessError as e:
        print(f"✗ Error running: {command}")
        print(f"Error: {e.stderr}")
        return None

def setup_project():
    """Setup the Library Management System"""
    print("🚀 Setting up Library Management System...\n")
    
    # Check Python version
    if sys.version_info < (3, 8):
        print("❌ Python 3.8 or higher is required")
        sys.exit(1)
    
    print(f"✓ Python {sys.version_info.major}.{sys.version_info.minor} detected")
    
    # Install dependencies
    print("\n📦 Installing dependencies...")
    run_command("pip install -r requirements.txt")
    
    # Run migrations
    print("\n🗄️ Setting up database...")
    run_command("python manage.py makemigrations")
    run_command("python manage.py migrate")
    
    # Create sample data
    print("\n📚 Creating sample data...")
    run_command("python manage.py populate_data")
    
    # Create superuser prompt
    print("\n👤 Create superuser (optional):")
    create_superuser = input("Do you want to create a superuser? (y/n): ").lower()
    if create_superuser == 'y':
        run_command("python manage.py createsuperuser")
    
    print("\n✅ Setup complete!")
    print("\n🎉 Your Library Management System is ready!")
    print("\nTo start the server:")
    print("  python manage.py runserver")
    print("\nThen visit:")
    print("  📖 API Documentation: http://127.0.0.1:8000/swagger/")
    print("  🔧 Admin Panel: http://127.0.0.1:8000/admin/")
    print("  🌐 API Base: http://127.0.0.1:8000/api/")
    
    print("\nSample credentials:")
    print("  👨‍💼 Librarian: librarian / librarian123")
    print("  🎓 Student: student / student123")

if __name__ == "__main__":
    setup_project()