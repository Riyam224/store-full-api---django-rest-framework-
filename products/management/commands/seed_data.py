from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model
from products.models import Brand, Category, Product

Customer = get_user_model()


class Command(BaseCommand):
    help = 'Seeds the database with sample data for makeup and clothing store'

    def handle(self, *args, **kwargs):
        self.stdout.write('Seeding database...')

        # Create superuser if not exists
        if not Customer.objects.filter(username='admin').exists():
            Customer.objects.create_superuser(
                username='admin',
                email='admin@store.com',
                password='admin123',
                first_name='Admin',
                last_name='User'
            )
            self.stdout.write(self.style.SUCCESS('✓ Created superuser (admin/admin123)'))

        # Create test user
        if not Customer.objects.filter(username='testuser').exists():
            Customer.objects.create_user(
                username='testuser',
                email='test@store.com',
                password='test123',
                first_name='Test',
                last_name='User',
                phone='1234567890',
                address='123 Test Street, Test City'
            )
            self.stdout.write(self.style.SUCCESS('✓ Created test user (testuser/test123)'))

        # Create categories
        categories_data = [
            {
                'name': 'Makeup',
                'description': 'Premium makeup products for all your beauty needs',
                'slug': 'makeup'
            },
            {
                'name': 'Clothing',
                'description': 'Fashionable clothing for every occasion',
                'slug': 'clothing'
            },
        ]

        categories = {}
        for cat_data in categories_data:
            category, created = Category.objects.get_or_create(
                slug=cat_data['slug'],
                defaults=cat_data
            )
            categories[cat_data['slug']] = category
            if created:
                self.stdout.write(self.style.SUCCESS(f'✓ Created category: {category.name}'))

        # Create brands
        brands_data = [
            # Makeup brands
            {'name': 'MAC Cosmetics', 'country': 'Canada', 'description': 'Professional makeup artist brand'},
            {'name': 'Maybelline', 'country': 'USA', 'description': 'Affordable quality makeup'},
            {'name': 'L\'Oréal Paris', 'country': 'France', 'description': 'Leading beauty brand'},
            {'name': 'NYX Professional Makeup', 'country': 'USA', 'description': 'Bold, edgy makeup'},
            {'name': 'Fenty Beauty', 'country': 'USA', 'description': 'Inclusive beauty for all'},

            # Clothing brands
            {'name': 'Zara', 'country': 'Spain', 'description': 'Fast fashion retailer'},
            {'name': 'H&M', 'country': 'Sweden', 'description': 'Affordable fashion'},
            {'name': 'Nike', 'country': 'USA', 'description': 'Athletic wear and sportswear'},
            {'name': 'Adidas', 'country': 'Germany', 'description': 'Sports and lifestyle brand'},
            {'name': 'Levi\'s', 'country': 'USA', 'description': 'Iconic denim brand'},
        ]

        brands = {}
        for brand_data in brands_data:
            brand, created = Brand.objects.get_or_create(
                name=brand_data['name'],
                defaults=brand_data
            )
            brands[brand_data['name']] = brand
            if created:
                self.stdout.write(self.style.SUCCESS(f'✓ Created brand: {brand.name}'))

        # Create makeup products
        makeup_products = [
            {
                'name': 'Matte Lipstick - Ruby Woo',
                'description': 'Iconic blue-red matte lipstick with a creamy formula.',
                'price': 19.99,
                'stock': 150,
                'brand': brands['MAC Cosmetics'],
                'category': categories['makeup'],
                'is_featured': True,
            },
            {
                'name': 'Fit Me Foundation',
                'description': 'Lightweight foundation that matches skin tone perfectly.',
                'price': 7.99,
                'stock': 200,
                'brand': brands['Maybelline'],
                'category': categories['makeup'],
                'is_featured': True,
            },
            {
                'name': 'Voluminous Mascara',
                'description': 'Bold volume mascara for dramatic lashes.',
                'price': 8.99,
                'stock': 180,
                'brand': brands['L\'Oréal Paris'],
                'category': categories['makeup'],
                'is_featured': False,
            },
            {
                'name': 'Epic Ink Liner',
                'description': 'Waterproof liquid eyeliner with precise tip.',
                'price': 9.99,
                'stock': 120,
                'brand': brands['NYX Professional Makeup'],
                'category': categories['makeup'],
                'is_featured': True,
            },
            {
                'name': 'Pro Filt\'r Foundation',
                'description': 'Soft matte longwear foundation in 50 shades.',
                'price': 35.00,
                'stock': 100,
                'brand': brands['Fenty Beauty'],
                'category': categories['makeup'],
                'is_featured': True,
            },
            {
                'name': 'Powder Blush',
                'description': 'Silky smooth blush for a natural glow.',
                'price': 24.00,
                'stock': 90,
                'brand': brands['MAC Cosmetics'],
                'category': categories['makeup'],
                'is_featured': False,
            },
            {
                'name': 'Lash Sensational Mascara',
                'description': 'Full fan effect mascara for curved lashes.',
                'price': 9.49,
                'stock': 160,
                'brand': brands['Maybelline'],
                'category': categories['makeup'],
                'is_featured': False,
            },
            {
                'name': 'True Match Concealer',
                'description': 'Multi-use concealer with buildable coverage.',
                'price': 10.99,
                'stock': 140,
                'brand': brands['L\'Oréal Paris'],
                'category': categories['makeup'],
                'is_featured': False,
            },
        ]

        # Create clothing products
        clothing_products = [
            {
                'name': 'Classic White T-Shirt',
                'description': 'Premium cotton white t-shirt, perfect for any casual look.',
                'price': 14.99,
                'stock': 300,
                'brand': brands['H&M'],
                'category': categories['clothing'],
                'is_featured': True,
            },
            {
                'name': 'Slim Fit Jeans',
                'description': 'Classic blue denim jeans with a modern slim fit.',
                'price': 79.99,
                'stock': 150,
                'brand': brands['Levi\'s'],
                'category': categories['clothing'],
                'is_featured': True,
            },
            {
                'name': 'Air Max Sneakers',
                'description': 'Iconic sneakers with visible air cushioning.',
                'price': 130.00,
                'stock': 80,
                'brand': brands['Nike'],
                'category': categories['clothing'],
                'is_featured': True,
            },
            {
                'name': 'Floral Summer Dress',
                'description': 'Lightweight floral print dress perfect for summer.',
                'price': 49.99,
                'stock': 120,
                'brand': brands['Zara'],
                'category': categories['clothing'],
                'is_featured': True,
            },
            {
                'name': 'Ultraboost Running Shoes',
                'description': 'High-performance running shoes with boost technology.',
                'price': 180.00,
                'stock': 60,
                'brand': brands['Adidas'],
                'category': categories['clothing'],
                'is_featured': False,
            },
            {
                'name': 'Leather Jacket',
                'description': 'Premium faux leather jacket with classic biker style.',
                'price': 89.99,
                'stock': 50,
                'brand': brands['Zara'],
                'category': categories['clothing'],
                'is_featured': True,
            },
            {
                'name': 'Hoodie Sweatshirt',
                'description': 'Comfortable cotton blend hoodie for everyday wear.',
                'price': 29.99,
                'stock': 200,
                'brand': brands['H&M'],
                'category': categories['clothing'],
                'is_featured': False,
            },
            {
                'name': 'Trucker Denim Jacket',
                'description': 'Iconic denim jacket with a timeless design.',
                'price': 98.00,
                'stock': 70,
                'brand': brands['Levi\'s'],
                'category': categories['clothing'],
                'is_featured': False,
            },
            {
                'name': 'Track Pants',
                'description': 'Classic 3-stripe track pants for sport and style.',
                'price': 55.00,
                'stock': 150,
                'brand': brands['Adidas'],
                'category': categories['clothing'],
                'is_featured': False,
            },
            {
                'name': 'Blazer - Office Wear',
                'description': 'Professional blazer for business and formal occasions.',
                'price': 79.99,
                'stock': 80,
                'brand': brands['Zara'],
                'category': categories['clothing'],
                'is_featured': False,
            },
        ]

        all_products = makeup_products + clothing_products

        for product_data in all_products:
            product, created = Product.objects.get_or_create(
                name=product_data['name'],
                defaults=product_data
            )
            if created:
                self.stdout.write(self.style.SUCCESS(f'✓ Created product: {product.name}'))

        self.stdout.write(self.style.SUCCESS('\n✅ Database seeded successfully!'))
        self.stdout.write(self.style.SUCCESS(f'   - {Category.objects.count()} categories'))
        self.stdout.write(self.style.SUCCESS(f'   - {Brand.objects.count()} brands'))
        self.stdout.write(self.style.SUCCESS(f'   - {Product.objects.count()} products'))
        self.stdout.write(self.style.SUCCESS(f'   - {Customer.objects.count()} users'))
