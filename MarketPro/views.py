from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.contrib.auth.models import User
from django.db.models import Sum, F
from .models import Category, Mahsulot, Savat, Buyurtma, OrderDetails, Tolov
from .forms import BuyurtmaForm
from django.db.models import Q
from django.contrib.auth.decorators import login_required
from .models import Foydalanuvchi



def home(request):
    products = Mahsulot.objects.all()
    categories = Category.objects.all()
    cart_count = 0
    if request.user.is_authenticated:
        try:
            customer = Foydalanuvchi.objects.get(email=request.user.email)
            cart_count = Savat.objects.filter(user=customer).count()
        except Foydalanuvchi.DoesNotExist:
            cart_count = 0
    context = {
        'latest_products': products,
        'categories': categories,
        'cart_count': cart_count,
    }
    return render(request, 'MarketPro/home.html', context)


def about(request):
    cart_count = 0
    if request.user.is_authenticated:
        try:
            customer = Foydalanuvchi.objects.get(email=request.user.email)
            cart_count = Savat.objects.filter(user=customer).count()
        except Foydalanuvchi.DoesNotExist:
            cart_count = 0
    return render(request, 'MarketPro/about.html', {'cart_count': cart_count})


def product_list(request):
    categories = Category.objects.all()
    products = Mahsulot.objects.all()

    query = request.GET.get('q')
    category_id = request.GET.get('category')

    if query:
        products = products.filter(
            Q(nomi__icontains=query) | Q(mahsulot_haqida__icontains=query)
        )

    if category_id:
        products = products.filter(category_id=category_id)

    cart_count = 0
    if request.user.is_authenticated:
        try:
            customer = Foydalanuvchi.objects.get(email=request.user.email)
            cart_count = Savat.objects.filter(user=customer).count()
        except Foydalanuvchi.DoesNotExist:
            cart_count = 0

    return render(request, 'MarketPro/product_list.html', {
        'categories': categories,
        'products': products,
        'query': query,
        'cart_count': cart_count
    })
        


def product_detail(request, product_id):
    product = get_object_or_404(Mahsulot.objects.select_related('category'), id=product_id)
    cart_count = 0
    if request.user.is_authenticated:
        try:
            customer = Foydalanuvchi.objects.get(email=request.user.email)
            cart_count = Savat.objects.filter(user=customer).count()
        except Foydalanuvchi.DoesNotExist:
            cart_count = 0
    return render(request, 'MarketPro/product_detail.html', {'product': product, 'cart_count': cart_count})


@login_required
def add_to_cart(request, product_id):
    product = get_object_or_404(Mahsulot, id=product_id)

    customer, created = Foydalanuvchi.objects.get_or_create(
        email=request.user.email,
        defaults={'ism': request.user.username} # Kerakli boshqa maydonlar
    )

    savat_item, created_item = Savat.objects.get_or_create(
        user=customer, 
        product=product
    )

    if created_item:
        messages.success(request, "Mahsulot savatga qo'shildi!")
    else:
        savat_item.miqdor += 1
        savat_item.save()
        messages.info(request, "Mahsulot miqdori yangilandi.")

    return redirect('product_detail', product_id=product.id)
    
@login_required
def cart_view(request):
    customer = get_object_or_404(Foydalanuvchi, email=request.user.email)
    cart_items = Savat.objects.filter(user=customer)
    total_price = sum(item.jami_narx for item in cart_items)
    cart_count = cart_items.count()
    return render(request, 'MarketPro/cart.html', {
        'cart_items': cart_items,
        'total_price': total_price,
        'cart_count': cart_count
    })

@login_required
def remove_from_cart(request, item_id):
    customer = get_object_or_404(Foydalanuvchi, email=request.user.email)
    cart_item = get_object_or_404(Savat, id=item_id, user=customer)
    cart_item.delete()
    messages.success(request, "Mahsulot savatdan o'chirildi.")
    return redirect('cart_view')


@login_required
def increase_cart_item(request, item_id):
    customer = get_object_or_404(Foydalanuvchi, email=request.user.email)
    cart_item = get_object_or_404(Savat, id=item_id, user=customer)
    cart_item.miqdor += 1
    cart_item.save()
    messages.success(request, "Mahsulot miqdori oshirildi.")
    return redirect('cart_view')


@login_required
def decrease_cart_item(request, item_id):
    customer = get_object_or_404(Foydalanuvchi, email=request.user.email)
    cart_item = get_object_or_404(Savat, id=item_id, user=customer)
    if cart_item.miqdor > 1:
        cart_item.miqdor -= 1
        cart_item.save()
        messages.success(request, "Mahsulot miqdori kamaytirildi.")
    else:
        cart_item.delete()
        messages.success(request, "Mahsulot savatdan o'chirildi.")
    return redirect('cart_view')

@login_required
def checkout(request):
    customer = get_object_or_404(Foydalanuvchi, email=request.user.email)
    cart_items = Savat.objects.filter(user=customer)

    if not cart_items.exists():
        messages.warning(request, "Savatingiz bo'sh!")
        return redirect('home')

    total_price = sum(item.jami_narx for item in cart_items)

    if request.method == 'POST':
        form = BuyurtmaForm(request.POST)
        if form.is_valid():
            order = form.save(commit=False)
            order.user = customer
            order.umumiy_narx = total_price
            order.save()

            # OrderDetails ga saqlash
            for item in cart_items:
                OrderDetails.objects.create(
                    order=order,
                    product=item.product,
                    miqdor=item.miqdor,
                    buyurtmaning_narxi=item.product.narx
                )
                # Ombordagi sonini kamaytirish
                item.product.ombordagi_soni -= item.miqdor
                item.product.save()

            # Savatni tozalash
            cart_items.delete()
            messages.success(request, "Buyurtmangiz muvaffaqiyatli qabul qilindi!")
            return render(request, 'MarketPro/success.html', {'order': order})
    else:
        form = BuyurtmaForm()

    cart_count = cart_items.count()
    return render(request, 'MarketPro/checkout.html', {
        'form': form,
        'cart_items': cart_items,
        'total_price': total_price,
        'cart_count': cart_count
    })


def create_order(request):
    cart_items = Savat.objects.filter(user=request.user)
    if not cart_items.exists():
        return redirect('product_list')

    if request.method == 'POST':
        form = BuyurtmaForm(request.POST)
        if form.is_valid():
            total_price = sum(item.miqdor * item.product.narx for item in cart_items)
            order = form.save(commit=False)
            order.user = request.user
            order.umumiy_narx = total_price
            order.save()

            for item in cart_items:
                OrderDetails.objects.create(
                    order=order, product=item.product,
                    miqdor=item.miqdor, buyurtmaning_narxi=item.product.narx
                )
                item.product.ombordagi_soni -= item.miqdor
                item.product.save()

            cart_items.delete()
            return redirect('payment_create', order_id=order.id)
    else:
        form = BuyurtmaForm()
    
    return render(request, 'MarketPro/checkout.html', {'form': form, 'cart_items': cart_items})


def payment_create(request, order_id):
    order = get_object_or_404(Buyurtma, id=order_id, user=request.user)
    if request.method == 'POST':
        tolov_turi = request.POST.get('tolov_turi')
        Tolov.objects.create(order=order, tolov_turi=tolov_turi, summa=order.umumiy_narx)
        order.buyurtma_holati = 'Paid'
        order.save()
        return render(request, 'MarketPro/success.html')
    return render(request, 'MarketPro/payment.html', {'order': order})


def signup_view(request):
    if request.method == 'POST':
        ism = request.POST.get('ism')
        email = request.POST.get('email')
        parol = request.POST.get('parol')
        if User.objects.filter(username=email).exists():
            messages.error(request, "Bu email band!")
        else:
            user = User.objects.create_user(username=email, email=email, password=parol, first_name=ism)
            messages.success(request, "Ro'yxatdan o'tdingiz!")
            return redirect('home')
    return render(request, 'MarketPro/royxatdan-otish.html')


def login_view(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        parol = request.POST.get('parol')
        user = authenticate(request, username=email, password=parol)
        if user is not None:
            login(request, user)
            return redirect('home')
        messages.error(request, "Xato!")
    return render(request, 'MarketPro/kirish.html')


def logout_view(request):
    logout(request)
    return redirect('product_list')


def get_cart_count(request):
    cart_count = 0
    if request.user.is_authenticated:
        try:
            customer = Foydalanuvchi.objects.get(email=request.user.email)
            cart_count = Savat.objects.filter(user=customer).count()
        except Foydalanuvchi.DoesNotExist:
            cart_count = 0
    return cart_count


def payment_methods(request):
    cart_count = get_cart_count(request)
    return render(request, 'MarketPro/payment_methods.html', {'cart_count': cart_count})


def returns(request):
    cart_count = get_cart_count(request)
    return render(request, 'MarketPro/returns.html', {'cart_count': cart_count})


def faq(request):
    cart_count = get_cart_count(request)
    return render(request, 'MarketPro/faq.html', {'cart_count': cart_count})


def contact(request):
    if request.method == 'POST':
        messages.success(request, "Xabaringiz muvaffaqiyatli yuborildi! Tez orada siz bilan bog'lanamiz.")

    cart_count = get_cart_count(request)
    return render(request, 'MarketPro/contact.html', {'cart_count': cart_count})