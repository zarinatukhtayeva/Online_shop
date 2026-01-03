from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('catalog/', views.product_list, name='product_list'),
    path('product/<int:product_id>/', views.product_detail, name='product_detail'),
    path('cart/', views.cart_view, name='cart_view'),
    path('add-to-cart/<int:product_id>/', views.add_to_cart, name='add_to_cart'),
    path('remove-from-cart/<int:item_id>/', views.remove_from_cart, name='remove_from_cart'),
    path('increase-cart-item/<int:item_id>/', views.increase_cart_item, name='increase_cart_item'),
    path('decrease-cart-item/<int:item_id>/', views.decrease_cart_item, name='decrease_cart_item'),
    path('checkout/', views.checkout, name='checkout'),
    path('order/create/', views.create_order, name='create_order'),
    path('payment/<int:order_id>/', views.payment_create, name='payment_create'),
    path('login/', views.login_view, name='login'),
    path('signup/', views.signup_view, name='signup'),
    path('logout/', views.logout_view, name='logout'),
    path('payment-methods/', views.payment_methods, name='payment_methods'),
    path('returns/', views.returns, name='returns'),
    path('faq/', views.faq, name='faq'),
    path('contact/', views.contact, name='contact'),
]


