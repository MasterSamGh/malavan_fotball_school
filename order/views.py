from django.shortcuts import render, redirect, get_object_or_404
from .models import *
from django.contrib import messages
from cart.models import Cart
from django.views.decorators.http import require_POST
from django.utils import timezone
from .forms import CouponForm


# Create your views here.

def order_detail(request, order_id):
    order = Order.objects.get(id=order_id)
    form = CouponForm()
    return render(request, 'order/order.html', {'order': order, 'form': form})


def order_create(request):
    if request.method == 'POST':
        form = OrderForm(request.POST)
        if form.is_valid():
            data = form.cleaned_data
            order = Order.objects.create(
                user_id=request.user.id,
                full_name=data['full_name'],
                address=data['address']
            )
        cart = Cart.objects.filter(user_id=request.user.id)

        for c in cart:
            ItemOrder.objects.create(
                order_id=order.id,
                user_id=request.user.id,
                type='course' if c.course_id else 'product',
                course_id=c.course_id if c.course_id else None,
                product_id=c.product_id if c.product_id else None,
                variant_id=c.variant_id,
                quantity=c.quantity
            )

        return redirect('order:order_detail', order.id)

    else:
        form = OrderForm()

    return render(request, 'order/order.html', {'form': form})


@require_POST
def coupon_order(request, order_id):
    order = get_object_or_404(Order, id=order_id)

    if request.method == 'POST':
        form = CouponForm(request.POST)
        if form.is_valid():
            code = form.cleaned_data['code']

            try:
                coupon = Coupon.objects.get(code=code)
                order.coupon = coupon
                order.save()
            except Coupon.DoesNotExist:
                messages.error(request, "کد تخفیف معتبر نیست")
    return redirect('order:order_detail', order_id=order.id)


def paid(request, order_id):
    order = get_object_or_404(Order, id=order_id)
    order.paid = True
    order.save()
    item = ItemOrder.objects.filter(order_id=order_id)
    for i in item:
        if i.product:
            if i.product.status == 'None':
                product = Product.objects.get(id=i.product.id)

                if product.amount < i.quantity:
                    messages.error(
                        request,
                        f"موجودی محصول {product.name} کافی نیست."
                    )
                    return redirect("cart:cart_detail")

                product.amount -= i.quantity
                product.save()
            else:
                if i.variant:
                    variant = Variants.objects.get(id=i.variant.id)

                    if variant.amount < i.quantity:
                        messages.error(
                            request,
                            f"موجودی واریانت {variant} کافی نیست."
                        )
                        return redirect("cart:cart_detail")

                    variant.amount -= i.quantity
                    variant.save()
        elif i.course:
            CourseRegistration.objects.filter(user=request.user, course=i.course).update(status='PAID')
    Cart.objects.filter(user=request.user).delete()
    return redirect('cart:cart_detail')
