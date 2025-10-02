from rest_framework import serializers
from django.contrib.auth import get_user_model
from .models import Brand, Category, Product, Order, OrderItem

Customer = get_user_model()


class CustomerSerializer(serializers.ModelSerializer):
    """Serializer for Customer model"""
    password = serializers.CharField(write_only=True, required=True, style={'input_type': 'password'})
    password2 = serializers.CharField(write_only=True, required=True, style={'input_type': 'password'}, label='Confirm Password')

    class Meta:
        model = Customer
        fields = ['id', 'username', 'email', 'password', 'password2', 'first_name', 'last_name',
                  'phone', 'address', 'gender', 'date_of_birth']
        extra_kwargs = {
            'email': {'required': True},
        }

    def validate(self, attrs):
        if attrs.get('password') != attrs.get('password2'):
            raise serializers.ValidationError({"password": "Password fields didn't match."})
        return attrs

    def create(self, validated_data):
        validated_data.pop('password2')
        password = validated_data.pop('password')
        user = Customer.objects.create(**validated_data)
        user.set_password(password)
        user.save()
        return user


class CustomerProfileSerializer(serializers.ModelSerializer):
    """Serializer for viewing customer profile"""
    class Meta:
        model = Customer
        fields = ['id', 'username', 'email', 'first_name', 'last_name',
                  'phone', 'address', 'gender', 'date_of_birth']
        read_only_fields = ['id', 'username']


class BrandSerializer(serializers.ModelSerializer):
    """Serializer for Brand model"""
    products_count = serializers.SerializerMethodField()

    class Meta:
        model = Brand
        fields = ['id', 'name', 'country', 'description', 'logo', 'products_count', 'created_at', 'updated_at']
        read_only_fields = ['created_at', 'updated_at']

    def get_products_count(self, obj):
        return obj.products.count()


class CategorySerializer(serializers.ModelSerializer):
    """Serializer for Category model"""
    products_count = serializers.SerializerMethodField()

    class Meta:
        model = Category
        fields = ['id', 'name', 'description', 'slug', 'image', 'products_count', 'created_at', 'updated_at']
        read_only_fields = ['slug', 'created_at', 'updated_at']

    def get_products_count(self, obj):
        return obj.products.filter(is_active=True).count()


class ProductSerializer(serializers.ModelSerializer):
    """Serializer for Product model"""
    category_name = serializers.CharField(source='category.name', read_only=True)
    brand_name = serializers.CharField(source='brand.name', read_only=True)
    is_in_stock = serializers.BooleanField(read_only=True)

    class Meta:
        model = Product
        fields = ['id', 'name', 'description', 'price', 'stock', 'image',
                  'category', 'category_name', 'brand', 'brand_name',
                  'is_featured', 'is_active', 'is_in_stock', 'created_at', 'updated_at']
        read_only_fields = ['created_at', 'updated_at']


class ProductDetailSerializer(ProductSerializer):
    """Detailed serializer for Product model"""
    category = CategorySerializer(read_only=True)
    brand = BrandSerializer(read_only=True)


class OrderItemSerializer(serializers.ModelSerializer):
    """Serializer for OrderItem model"""
    product_name = serializers.CharField(source='product.name', read_only=True)
    subtotal = serializers.DecimalField(max_digits=10, decimal_places=2, read_only=True)

    class Meta:
        model = OrderItem
        fields = ['id', 'product', 'product_name', 'quantity', 'price', 'subtotal']
        read_only_fields = ['price', 'subtotal']


class OrderSerializer(serializers.ModelSerializer):
    """Serializer for Order model"""
    items = OrderItemSerializer(many=True, read_only=True)
    user_username = serializers.CharField(source='user.username', read_only=True)

    class Meta:
        model = Order
        fields = ['id', 'user', 'user_username', 'status', 'total_price',
                  'shipping_address', 'notes', 'items', 'created_at', 'updated_at']
        read_only_fields = ['user', 'total_price', 'created_at', 'updated_at']


class OrderCreateSerializer(serializers.ModelSerializer):
    """Serializer for creating orders"""
    items = serializers.ListField(write_only=True)

    class Meta:
        model = Order
        fields = ['shipping_address', 'notes', 'items']

    def validate_items(self, value):
        if not value:
            raise serializers.ValidationError("Order must contain at least one item.")

        for item in value:
            if 'product_id' not in item or 'quantity' not in item:
                raise serializers.ValidationError("Each item must have product_id and quantity.")

            if item['quantity'] <= 0:
                raise serializers.ValidationError("Quantity must be greater than 0.")

            try:
                product = Product.objects.get(id=item['product_id'], is_active=True)
                if product.stock < item['quantity']:
                    raise serializers.ValidationError(f"Insufficient stock for {product.name}.")
            except Product.DoesNotExist:
                raise serializers.ValidationError(f"Product with id {item['product_id']} does not exist.")

        return value

    def create(self, validated_data):
        items_data = validated_data.pop('items')
        user = self.context['request'].user

        # Create order
        order = Order.objects.create(
            user=user,
            shipping_address=validated_data['shipping_address'],
            notes=validated_data.get('notes', '')
        )

        # Create order items
        for item_data in items_data:
            product = Product.objects.get(id=item_data['product_id'])
            OrderItem.objects.create(
                order=order,
                product=product,
                quantity=item_data['quantity'],
                price=product.price
            )

            # Update product stock
            product.stock -= item_data['quantity']
            product.save()

        # Calculate total
        order.calculate_total()

        return order
