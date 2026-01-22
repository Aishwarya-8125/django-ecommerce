from django.shortcuts import render, redirect
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from .models import Cart, CartItem
from home.models import Product
from .models import Order, OrderItem


def add_to_cart(request, product_id):
    product = Product.objects.get(id=product_id)
    cart, created = Cart.objects.get_or_create(user=request.user)
    CartItem.objects.create(cart=cart, product=product)
    return redirect('store_home')

def view_cart(request):
    cart = Cart.objects.get(user=request.user)
    items = CartItem.objects.filter(cart=cart)
    return render(request, 'store/cart.html', {'items': items})


@login_required
def add_to_cart(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    cart = request.user.cart

    item, created = CartItem.objects.get_or_create(
        cart=cart,
        product=product
    )

    if not created:
        item.quantity += 1
    item.save()

    return redirect('view_cart')

@login_required
def view_cart(request):
    cart = request.user.cart
    items = cart.items.all()
    total = sum(item.subtotal() for item in items)

    return render(request, 'store/cart.html', {
        'items': items,
        'total': total
    })

@login_required
def checkout(request):
    cart = request.user.cart
    items = cart.items.all()

    if not items.exists():
        return redirect('view_cart')

    total = sum(item.subtotal() for item in items)

    # Create order
    order = Order.objects.create(
        user=request.user,
        total_price=total
    )

    # Create order items
    for item in items:
        OrderItem.objects.create(
            order=order,
            product=item.product,
            quantity=item.quantity,
            price=item.product.price
        )

    # Clear cart
    items.delete()

    return render(request, 'store/order_success.html', {
        'order': order
    })
