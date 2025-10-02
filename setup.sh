#!/bin/bash

# Store API Setup Script
# This script will set up the entire project

echo "🚀 Setting up Store API..."

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "📦 Creating virtual environment..."
    python3 -m venv venv
fi

# Activate virtual environment
echo "🔧 Activating virtual environment..."
source venv/bin/activate

# Install dependencies
echo "📥 Installing dependencies..."
pip install -r requirements.txt

# Create necessary directories
echo "📁 Creating directories..."
mkdir -p static/img media/products media/brands media/categories

# Run migrations
echo "🗄️  Running database migrations..."
python manage.py makemigrations
python manage.py migrate

# Seed database
echo "🌱 Seeding database with sample data..."
python manage.py seed_data

# Collect static files
echo "📦 Collecting static files..."
python manage.py collectstatic --noinput

echo ""
echo "✅ Setup complete!"
echo ""
echo "To start the server:"
echo "  source venv/bin/activate"
echo "  python manage.py runserver"
echo ""
echo "Default credentials:"
echo "  Admin: admin / admin123"
echo "  User:  testuser / test123"
echo ""
echo "Access points:"
echo "  Frontend:  http://127.0.0.1:8000/"
echo "  Admin:     http://127.0.0.1:8000/admin/"
echo "  API:       http://127.0.0.1:8000/api/"
echo "  Swagger:   http://127.0.0.1:8000/swagger/"
echo ""
