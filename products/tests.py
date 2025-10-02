from django.test import TestCase
from django.contrib.auth import get_user_model
from rest_framework.test import APITestCase, APIClient
from rest_framework import status
from .models import Brand, Category, Product, Order, OrderItem

Customer = get_user_model()


class BrandAPITestCase(APITestCase):
    """Test cases for Brand API"""

    def setUp(self):
        self.client = APIClient()
        self.admin = Customer.objects.create_superuser(
            username='admin', email='admin@test.com', password='admin123'
        )
        self.brand_data = {
            'name': 'Test Brand',
            'country': 'USA',
            'description': 'Test brand description'
        }

    def test_list_brands(self):
        """Test listing brands"""
        Brand.objects.create(**self.brand_data)
        response = self.client.get('/api/brands/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data['results']), 1)

    def test_create_brand_as_admin(self):
        """Test creating brand as admin"""
        self.client.force_authenticate(user=self.admin)
        response = self.client.post('/api/brands/', self.brand_data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Brand.objects.count(), 1)

    def test_create_brand_as_anonymous(self):
        """Test creating brand as anonymous user should fail"""
        response = self.client.post('/api/brands/', self.brand_data)
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)


class CategoryAPITestCase(APITestCase):
    """Test cases for Category API"""

    def setUp(self):
        self.client = APIClient()
        self.category = Category.objects.create(
            name='Makeup',
            description='Beauty products'
        )

    def test_list_categories(self):
        """Test listing categories"""
        response = self.client.get('/api/categories/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertGreaterEqual(len(response.data['results']), 1)

    def test_retrieve_category_by_slug(self):
        """Test retrieving category by slug"""
        response = self.client.get(f'/api/categories/{self.category.slug}/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['name'], 'Makeup')


class ProductAPITestCase(APITestCase):
    """Test cases for Product API"""

    def setUp(self):
        self.client = APIClient()
        self.category = Category.objects.create(name='Makeup')
        self.brand = Brand.objects.create(name='Test Brand')
        self.product = Product.objects.create(
            name='Test Product',
            description='Test description',
            price=29.99,
            stock=100,
            category=self.category,
            brand=self.brand,
            is_featured=True
        )

    def test_list_products(self):
        """Test listing products"""
        response = self.client.get('/api/products/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertGreaterEqual(len(response.data['results']), 1)

    def test_retrieve_product(self):
        """Test retrieving single product"""
        response = self.client.get(f'/api/products/{self.product.id}/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['name'], 'Test Product')

    def test_featured_products(self):
        """Test featured products endpoint"""
        response = self.client.get('/api/products/featured/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertGreaterEqual(len(response.data), 1)

    def test_filter_by_category(self):
        """Test filtering products by category"""
        response = self.client.get(f'/api/products/?category={self.category.id}')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        for product in response.data['results']:
            self.assertEqual(product['category'], self.category.id)


class OrderAPITestCase(APITestCase):
    """Test cases for Order API"""

    def setUp(self):
        self.client = APIClient()
        self.user = Customer.objects.create_user(
            username='testuser', email='test@test.com', password='test123'
        )
        self.category = Category.objects.create(name='Makeup')
        self.product = Product.objects.create(
            name='Test Product',
            description='Test',
            price=29.99,
            stock=100,
            category=self.category
        )

    def test_create_order_authenticated(self):
        """Test creating order as authenticated user"""
        self.client.force_authenticate(user=self.user)

        order_data = {
            'shipping_address': '123 Test Street, Test City',
            'notes': 'Test order',
            'items': [
                {'product_id': self.product.id, 'quantity': 2}
            ]
        }

        response = self.client.post('/api/orders/', order_data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Order.objects.count(), 1)

        order = Order.objects.first()
        self.assertEqual(order.user, self.user)
        self.assertEqual(order.items.count(), 1)

    def test_create_order_unauthenticated(self):
        """Test creating order as unauthenticated user should fail"""
        order_data = {
            'shipping_address': '123 Test Street',
            'items': [{'product_id': self.product.id, 'quantity': 1}]
        }

        response = self.client.post('/api/orders/', order_data, format='json')
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_list_own_orders(self):
        """Test user can only see their own orders"""
        self.client.force_authenticate(user=self.user)

        # Create order
        order = Order.objects.create(
            user=self.user,
            shipping_address='123 Test St',
            total_price=59.98
        )

        response = self.client.get('/api/orders/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data['results']), 1)


class AuthenticationTestCase(APITestCase):
    """Test cases for Authentication"""

    def setUp(self):
        self.client = APIClient()
        self.register_url = '/api/auth/register/'
        self.login_url = '/api/auth/login/'

    def test_register_user(self):
        """Test user registration"""
        user_data = {
            'username': 'newuser',
            'email': 'new@test.com',
            'password': 'newpass123',
            'password2': 'newpass123',
            'first_name': 'New',
            'last_name': 'User'
        }

        response = self.client.post(self.register_url, user_data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertIn('tokens', response.data)
        self.assertIn('access', response.data['tokens'])

    def test_register_password_mismatch(self):
        """Test registration with mismatched passwords"""
        user_data = {
            'username': 'newuser',
            'email': 'new@test.com',
            'password': 'pass123',
            'password2': 'different123'
        }

        response = self.client.post(self.register_url, user_data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_login_user(self):
        """Test user login"""
        # Create user
        user = Customer.objects.create_user(
            username='testuser',
            email='test@test.com',
            password='test123'
        )

        login_data = {
            'username': 'testuser',
            'password': 'test123'
        }

        response = self.client.post(self.login_url, login_data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn('access', response.data)
        self.assertIn('refresh', response.data)


class ModelTestCase(TestCase):
    """Test cases for Models"""

    def test_category_slug_generation(self):
        """Test that category slug is auto-generated"""
        category = Category.objects.create(name='Test Category')
        self.assertEqual(category.slug, 'test-category')

    def test_product_is_in_stock(self):
        """Test product stock property"""
        category = Category.objects.create(name='Test')
        product = Product.objects.create(
            name='Test Product',
            description='Test',
            price=10.00,
            stock=5,
            category=category
        )
        self.assertTrue(product.is_in_stock)

        product.stock = 0
        product.save()
        self.assertFalse(product.is_in_stock)

    def test_order_calculate_total(self):
        """Test order total calculation"""
        user = Customer.objects.create_user(username='test', password='test')
        category = Category.objects.create(name='Test')
        product1 = Product.objects.create(
            name='Product 1', description='Test', price=10.00, stock=10, category=category
        )
        product2 = Product.objects.create(
            name='Product 2', description='Test', price=20.00, stock=10, category=category
        )

        order = Order.objects.create(user=user, shipping_address='Test')
        OrderItem.objects.create(order=order, product=product1, quantity=2, price=10.00)
        OrderItem.objects.create(order=order, product=product2, quantity=1, price=20.00)

        total = order.calculate_total()
        self.assertEqual(total, 40.00)
        self.assertEqual(order.total_price, 40.00)
