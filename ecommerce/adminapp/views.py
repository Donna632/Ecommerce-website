from django.shortcuts import redirect, render, get_object_or_404
from django.contrib.auth.models import User 
from usersapp.models import Order
from .models import Product 
from django.db.models import Sum
from django.contrib.auth.decorators import login_required

# Create your views here.
def view_users(request):
    if not request.user.is_staff:
        return redirect('login')
    
    users=User.objects.all()
    return render(request,'adminapp/view_users.html',{'users':users})

def add_product(request):
    if not request.user.is_staff:
        return redirect('login')
    
    if request.method=='POST':
        Product.objects.create(
            name=request.POST['name'],
            price=request.POST['price'],
            stock=request.POST['stock'],
            description=request.POST['description'],
            image=request.FILES['image']
        )
    return render(request,'adminapp/add_product.html')  

def view_orders(request):
    if not request.user.is_staff:
        return redirect('login')
    
    orders=Order.objects.all()
    return render(request,'adminapp/orders.html',{'orders':orders})

def sales_report(request):
    if not request.user.is_staff:
        return redirect('login')
    
    total = Order.objects.aggregate(Sum('total_price'))
    return render(request, 'adminapp/sales_report.html', {'total': total})

def update_order_status(request, order_id):
    if not request.user.is_staff:
        return redirect('login')

    order = get_object_or_404(Order, id=order_id)

    if request.method == 'POST':
        order.status = request.POST['status']
        order.save()
        return redirect('view_orders')

    return render(request, 'adminapp/update_status.html', {'order': order})