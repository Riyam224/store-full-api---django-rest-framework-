from django.urls import path
from .frontend_views import (
    HomeView, CategoryView, ProductDetailView,
    CartView, CheckoutView, LoginView
)

urlpatterns = [
    path('', HomeView.as_view(), name='home'),
    path('category/<slug:slug>/', CategoryView.as_view(), name='category'),
    path('product/<int:id>/', ProductDetailView.as_view(), name='product_detail'),
    path('cart/', CartView.as_view(), name='cart'),
    path('checkout/', CheckoutView.as_view(), name='checkout'),
    path('login/', LoginView.as_view(), name='login'),
]
