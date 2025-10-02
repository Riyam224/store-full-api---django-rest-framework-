from django.shortcuts import render
from django.views.generic import TemplateView


class HomeView(TemplateView):
    """Homepage view"""
    template_name = 'frontend/home.html'


class CategoryView(TemplateView):
    """Category products view"""
    template_name = 'frontend/category.html'


class ProductDetailView(TemplateView):
    """Product detail view"""
    template_name = 'frontend/product_detail.html'


class CartView(TemplateView):
    """Shopping cart view"""
    template_name = 'frontend/cart.html'


class CheckoutView(TemplateView):
    """Checkout view"""
    template_name = 'frontend/checkout.html'


class LoginView(TemplateView):
    """Login/Register view"""
    template_name = 'frontend/login.html'
