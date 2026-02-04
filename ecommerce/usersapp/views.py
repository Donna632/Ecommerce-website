from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User

from .models import Order, OrderItem
from adminapp.models import Product


# ---------------------------
# REGISTER
# ---------------------------
def register(request):
    if request.method == 'POST':
        User.objects.create_user(
            username=request.POST['username'],
            password=request.POST['password']
        )
        return redirect('login')

    return render(request, 'users/register.html')


# ---------------------------
# LOGIN
# ---------------------------
def user_login(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']

        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            return redirect(request.GET.get('next', '/'))

    return render(request, 'users/login.html')


# ---------------------------
# ADD TO CART (SESSION)
# ---------------------------
@login_required(login_url='/users/login/')
def add_to_cart(request):
    if request.method == 'POST':
        product_id = str(request.POST.get('product_id'))

        cart = request.session.get('cart', {})
        cart[product_id] = cart.get(product_id, 0) + 1

        request.session['cart'] = cart
        request.session.modified = True

    return redirect('view_cart')


# ---------------------------
# VIEW CART
# ---------------------------
@login_required(login_url='/users/login/')
def view_cart(request):
    cart = request.session.get('cart', {})
    products = []
    total = 0

    for product_id, qty in cart.items():
        product = Product.objects.get(id=product_id)
        subtotal = product.price * qty
        total += subtotal

        products.append({
            'product': product,
            'quantity': qty,
            'subtotal': subtotal
        })

    return render(request, 'users/cart.html', {
        'products': products,
        'total': total
    })


# ---------------------------
# PLACE ORDER (CHECKOUT)
# ---------------------------
@login_required(login_url='/users/login/')
def place_order(request):
    cart = request.session.get('cart', {})

    if not cart:
        return redirect('view_cart')

    # Create one Order entry per cart item (matches current DB migrations)
    for product_id, qty in cart.items():
        product = Product.objects.get(id=product_id)
        total = product.price * qty

        order = Order.objects.create(
            user=request.user,
            product=product,
            quantity=qty,
            total_price=total
        )

        # Also create OrderItem record so both models are populated
        OrderItem.objects.create(
            order=order,
            product=product,
            quantity=qty,
            price=product.price
        )

        # update stock
        if hasattr(product, 'stock'):
            product.stock = max(0, product.stock - qty)
            product.save()

    request.session['cart'] = {}
    request.session.modified = True
    return redirect('my_orders')


# ---------------------------
# MY ORDERS
# ---------------------------
@login_required(login_url='/users/login/')
def my_orders(request):
    orders = Order.objects.filter(user=request.user)
    return render(request, 'users/my_orders.html', {'orders': orders})
