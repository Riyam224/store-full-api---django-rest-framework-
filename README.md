# 🛍️ Store API - Makeup & Clothing E-Commerce Platform

A complete, production-ready e-commerce API built with Django REST Framework for selling makeup and clothing products. Features a full REST API with JWT authentication, admin panel, and a modern frontend.

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![Django](https://img.shields.io/badge/Django-4.2-green.svg)
![DRF](https://img.shields.io/badge/DRF-3.14-red.svg)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)

## ✨ Features

### Backend API
- ✅ **Complete REST API** with Django REST Framework
- ✅ **JWT Authentication** with access & refresh tokens
- ✅ **User Management** - Registration, Login, Profile
- ✅ **Product Management** - CRUD operations with filtering & search
- ✅ **Category & Brand Management** - Organize products efficiently
- ✅ **Shopping Cart & Orders** - Full e-commerce workflow
- ✅ **Permissions** - Role-based access (Admin/User)
- ✅ **Auto-generated API Documentation** - Swagger/ReDoc
- ✅ **Pagination** - Efficient data loading
- ✅ **CORS Enabled** - Ready for frontend integration

### Admin Panel
- ✅ **Django Admin** - Fully configured admin interface
- ✅ **Advanced Filters** - Filter by category, brand, price, status
- ✅ **Search Functionality** - Quick product/order lookup
- ✅ **Inline Editing** - Manage order items directly
- ✅ **Custom Actions** - Bulk operations support

### Frontend
- ✅ **Modern UI** - Clean, responsive design
- ✅ **Homepage** - Featured products & categories
- ✅ **Product Catalog** - Browse by category with filters
- ✅ **Product Details** - Comprehensive product information
- ✅ **Shopping Cart** - LocalStorage-based cart system
- ✅ **Checkout** - Place orders with authentication
- ✅ **User Authentication** - Login/Register pages

### Database & Testing
- ✅ **SQLite** - Quick setup (easily swap to PostgreSQL)
- ✅ **Seed Data** - Example products for testing
- ✅ **Unit Tests** - Comprehensive test coverage
- ✅ **Database Migrations** - Version-controlled schema

---

## 📋 Requirements

- Python 3.8+
- pip (Python package manager)
- Virtual environment (recommended)

---

## 🚀 Installation & Setup

### 1. Clone or Navigate to Project Directory

```bash
cd /Users/r/StudioProjects/personal\ projects\ /api\ with\ django/store_api
```

### 2. Create Virtual Environment

```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# On macOS/Linux:
source venv/bin/activate
# On Windows:
venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Run Database Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### 5. Create Static Files Directory

```bash
mkdir -p static/img media/products media/brands media/categories
```

### 6. Seed Database with Example Data

```bash
python manage.py seed_data
```

This creates:
- **Admin user**: `admin` / `admin123`
- **Test user**: `testuser` / `test123`
- **2 Categories**: Makeup, Clothing
- **10 Brands**: MAC, Maybelline, Zara, Nike, etc.
- **18 Products**: Mix of makeup and clothing items

### 7. Create Superuser (Optional - if not using seed data)

```bash
python manage.py createsuperuser
```

### 8. Run Development Server

```bash
python manage.py runserver
```

The application will be available at:
- **Frontend**: http://127.0.0.1:8000/
- **API Root**: http://127.0.0.1:8000/api/
- **Admin Panel**: http://127.0.0.1:8000/admin/
- **Swagger Docs**: http://127.0.0.1:8000/swagger/
- **ReDoc**: http://127.0.0.1:8000/redoc/

---

## 📚 API Endpoints

### Authentication
```
POST   /api/auth/register/          - Register new user
POST   /api/auth/login/             - Login (get JWT tokens)
POST   /api/auth/token/refresh/     - Refresh access token
GET    /api/auth/profile/           - Get user profile
PUT    /api/auth/profile/           - Update user profile
```

### Products
```
GET    /api/products/               - List all products (paginated)
GET    /api/products/{id}/          - Get product details
POST   /api/products/               - Create product (admin only)
PUT    /api/products/{id}/          - Update product (admin only)
DELETE /api/products/{id}/          - Delete product (admin only)
GET    /api/products/featured/      - Get featured products
GET    /api/products/category/{slug}/ - Get products by category
```

### Categories
```
GET    /api/categories/             - List all categories
GET    /api/categories/{slug}/      - Get category by slug
POST   /api/categories/             - Create category (admin only)
PUT    /api/categories/{slug}/      - Update category (admin only)
DELETE /api/categories/{slug}/      - Delete category (admin only)
```

### Brands
```
GET    /api/brands/                 - List all brands
GET    /api/brands/{id}/            - Get brand details
POST   /api/brands/                 - Create brand (admin only)
PUT    /api/brands/{id}/            - Update brand (admin only)
DELETE /api/brands/{id}/            - Delete brand (admin only)
```

### Orders
```
GET    /api/orders/                 - List user's orders
GET    /api/orders/{id}/            - Get order details
POST   /api/orders/                 - Create new order
POST   /api/orders/{id}/update_status/ - Update order status (admin only)
```

---

## 🔐 Authentication Guide

### Register New User

```bash
curl -X POST http://127.0.0.1:8000/api/auth/register/ \
  -H "Content-Type: application/json" \
  -d '{
    "username": "johndoe",
    "email": "john@example.com",
    "password": "securepass123",
    "password2": "securepass123",
    "first_name": "John",
    "last_name": "Doe"
  }'
```

### Login

```bash
curl -X POST http://127.0.0.1:8000/api/auth/login/ \
  -H "Content-Type: application/json" \
  -d '{
    "username": "johndoe",
    "password": "securepass123"
  }'
```

Response:
```json
{
  "access": "eyJ0eXAiOiJKV1QiLCJhbGc...",
  "refresh": "eyJ0eXAiOiJKV1QiLCJhbGc..."
}
```

### Use Access Token

```bash
curl -X GET http://127.0.0.1:8000/api/products/ \
  -H "Authorization: Bearer eyJ0eXAiOiJKV1QiLCJhbGc..."
```

---

## 🎨 Frontend Pages

- **/** - Homepage with categories and featured products
- **/category/{slug}/** - Category products with filters
- **/product/{id}/** - Product detail page
- **/cart/** - Shopping cart
- **/checkout/** - Checkout and order placement
- **/login/** - Login & Registration

---

## 🧪 Running Tests

Run the complete test suite:

```bash
python manage.py test
```

Run specific test cases:

```bash
python manage.py test products.tests.ProductAPITestCase
python manage.py test products.tests.OrderAPITestCase
```

---

## 🗂️ Project Structure

```
store_api/
├── store_api/              # Main project configuration
│   ├── settings.py         # Django settings
│   ├── urls.py            # Root URL configuration
│   ├── wsgi.py            # WSGI configuration
│   └── asgi.py            # ASGI configuration
│
├── products/               # Main app
│   ├── models.py          # Database models
│   ├── serializers.py     # DRF serializers
│   ├── views.py           # API views
│   ├── urls.py            # API routes
│   ├── admin.py           # Admin configuration
│   ├── permissions.py     # Custom permissions
│   ├── tests.py           # Unit tests
│   ├── frontend_views.py  # Frontend template views
│   ├── frontend_urls.py   # Frontend routes
│   └── management/        # Custom management commands
│       └── commands/
│           └── seed_data.py
│
├── templates/              # HTML templates
│   └── frontend/
│       ├── base.html
│       ├── home.html
│       ├── category.html
│       ├── product_detail.html
│       ├── cart.html
│       ├── checkout.html
│       └── login.html
│
├── static/                 # Static files
│   ├── css/
│   │   └── style.css
│   ├── js/
│   │   └── main.js
│   └── img/
│
├── media/                  # User uploads
│   ├── products/
│   ├── brands/
│   └── categories/
│
├── manage.py               # Django management script
├── requirements.txt        # Python dependencies
└── README.md              # This file
```

---

## 🔧 Configuration

### Database Configuration

By default, the project uses SQLite. To switch to PostgreSQL:

1. Install PostgreSQL driver:
```bash
pip install psycopg2-binary
```

2. Update `settings.py`:
```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'store_db',
        'USER': 'your_user',
        'PASSWORD': 'your_password',
        'HOST': 'localhost',
        'PORT': '5432',
    }
}
```

### Environment Variables

Create a `.env` file for sensitive data:

```env
SECRET_KEY=your-secret-key-here
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1
DATABASE_URL=sqlite:///db.sqlite3
```

---

## 📊 Database Models

### Customer (Extended User)
- Username, Email, Password
- First Name, Last Name
- Phone, Address, Gender, Date of Birth

### Category
- Name, Description, Slug
- Image (optional)

### Brand
- Name, Country, Description
- Logo (optional)

### Product
- Name, Description, Price, Stock
- Category (FK), Brand (FK)
- Image, Featured Status, Active Status

### Order
- User (FK), Status, Total Price
- Shipping Address, Notes
- Created/Updated timestamps

### OrderItem
- Order (FK), Product (FK)
- Quantity, Price (at time of order)

---

## 🛡️ Permissions

- **Public**: Can view products, categories, brands
- **Authenticated Users**: Can create orders, view own orders
- **Admin Users**: Full CRUD on all resources

---

## 🎯 Example Usage

### Create an Order

```bash
curl -X POST http://127.0.0.1:8000/api/orders/ \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "shipping_address": "123 Main St, City, Country",
    "notes": "Please deliver after 5 PM",
    "items": [
      {"product_id": 1, "quantity": 2},
      {"product_id": 3, "quantity": 1}
    ]
  }'
```

### Filter Products by Category

```bash
curl http://127.0.0.1:8000/api/products/?category=1
```

### Search Products

```bash
curl http://127.0.0.1:8000/api/products/?search=lipstick
```

---

## 🤝 Contributing

Contributions are welcome! Please follow these steps:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

---

## 📝 License

This project is open source and available under the [MIT License](LICENSE).

---

## 🐛 Known Issues & Troubleshooting

### Issue: Static files not loading
**Solution**: Run `python manage.py collectstatic`

### Issue: CORS errors
**Solution**: Check `CORS_ALLOW_ALL_ORIGINS` in settings.py

### Issue: JWT token expired
**Solution**: Use the refresh token endpoint to get a new access token

---

## 📧 Support

For issues and questions:
- Create an issue on GitHub
- Email: support@storeapi.local

---

## 🎉 Credits

Built with:
- Django 4.2
- Django REST Framework 3.14
- djangorestframework-simplejwt
- drf-yasg (Swagger/OpenAPI)
- django-cors-headers

---

## 🚀 What's Next?

Future enhancements:
- [ ] Product reviews & ratings
- [ ] Wishlist functionality
- [ ] Payment gateway integration (Stripe/PayPal)
- [ ] Email notifications
- [ ] Advanced search with Elasticsearch
- [ ] Product recommendations
- [ ] Inventory management
- [ ] Multi-image product gallery
- [ ] Discount codes & promotions
- [ ] Admin dashboard analytics

---

**Happy Coding! 🎨👗💄**
