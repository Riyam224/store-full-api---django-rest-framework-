# 🚀 Quick Start Guide

Get the Store API up and running in 5 minutes!

## Option 1: Automated Setup (Recommended)

```bash
# Make setup script executable (if not already)
chmod +x setup.sh

# Run setup script
./setup.sh

# Start the server
source venv/bin/activate
python manage.py runserver
```

## Option 2: Manual Setup

```bash
# 1. Create virtual environment
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# 2. Install dependencies
pip install -r requirements.txt

# 3. Create directories
mkdir -p static/img media/products media/brands media/categories

# 4. Run migrations
python manage.py makemigrations
python manage.py migrate

# 5. Seed database
python manage.py seed_data

# 6. Start server
python manage.py runserver
```

## 🎯 Access Points

Once the server is running:

- **Homepage**: http://127.0.0.1:8000/
- **Admin Panel**: http://127.0.0.1:8000/admin/
- **API Root**: http://127.0.0.1:8000/api/
- **Swagger Docs**: http://127.0.0.1:8000/swagger/
- **ReDoc**: http://127.0.0.1:8000/redoc/

## 🔑 Default Credentials

### Admin User
- **Username**: `admin`
- **Password**: `admin123`

### Test User
- **Username**: `testuser`
- **Password**: `test123`

## 📱 Quick API Test

### Get all products
```bash
curl http://127.0.0.1:8000/api/products/
```

### Register a new user
```bash
curl -X POST http://127.0.0.1:8000/api/auth/register/ \
  -H "Content-Type: application/json" \
  -d '{
    "username": "newuser",
    "email": "new@example.com",
    "password": "pass123",
    "password2": "pass123"
  }'
```

### Login
```bash
curl -X POST http://127.0.0.1:8000/api/auth/login/ \
  -H "Content-Type: application/json" \
  -d '{
    "username": "testuser",
    "password": "test123"
  }'
```

## 🧪 Run Tests

```bash
python manage.py test
```

## 📚 Next Steps

1. Explore the Swagger documentation at `/swagger/`
2. Try the frontend at `/`
3. Check out the admin panel at `/admin/`
4. Read the full [README.md](README.md) for detailed documentation

## 🐛 Troubleshooting

### Port already in use
```bash
python manage.py runserver 8001
```

### Static files not loading
```bash
python manage.py collectstatic
```

### Database issues
```bash
rm db.sqlite3
python manage.py migrate
python manage.py seed_data
```

---

Happy coding! 🎉
