from django.shortcuts import render, redirect, get_object_or_404
from home.models import *
from .models import *
from order.models import OrderForm
from django.contrib import messages
from home.models import CourseRegistration


# Create your views here.

def cart_detail(request):
    cart = Cart.objects.filter(user_id=request.user.id)
    user = request.user
    total = 0

    for p in cart:
        if p.product:
            if p.product.status != 'None':
                total += p.variant.total_price * p.quantity
            else:
                total += p.product.total_price * p.quantity
        elif p.course:
            total += p.course.price * p.quantity

    initial_data = {}

    course_item = cart.filter(course__isnull=False).first()
    if course_item:
        registration = CourseRegistration.objects.filter(
            user=request.user,
            course=course_item.course
        ).order_by('-id').first()

        if registration:
            initial_data['full_name'] = registration.full_name
            initial_data['phone'] = registration.phone

    form = OrderForm(initial=initial_data)

    return render(request, 'cart/cart.html', {
        'cart': cart,
        'total': total,
        'form': form,
        'user': user
    })


def add_cart(request, id):
    url = request.META.get('HTTP_REFERER')
    product = Product.objects.get(id=id)
    if product.status != 'None':
        if product.amount <= 0:
            messages.error(request, "این محصول در حال حاضر ناموجود است.")
            return redirect(url)
        var_id = request.POST.get('select')
        variant = Variants.objects.get(id=var_id)

        if variant.amount <= 0:
            messages.error(request, "این محصول در حال حاضر ناموجود است.")
            return redirect(url)
        data = Cart.objects.filter(user_id=request.user.id, variant_id=var_id)
        if data:
            check = 'yes'
        else:
            check = 'no'
    else:
        data = Cart.objects.filter(user_id=request.user.id, product_id=id)
        if data:
            check = 'yes'
        else:
            check = 'no'
    if request.method == 'POST':
        form = CartForm(request.POST)
        var_id = request.POST.get('select')
        if form.is_valid():
            info = form.cleaned_data['quantity']
            if product.status == 'None':
                if info > product.amount:
                    messages.error(
                        request,
                        f"حداکثر {product.amount} عدد از این محصول موجود است."
                    )
                    return redirect(url)
            else:
                if info > variant.amount:
                    messages.error(
                        request,
                        f"حداکثر {variant.amount} عدد از این محصول موجود است."
                    )
                    return redirect(url)
            if check == 'yes':

                if product.status != 'None':

                    shop = Cart.objects.get(
                        user_id=request.user.id,
                        product_id=id,
                        variant_id=var_id
                    )

                    if shop.quantity + info > variant.amount:
                        messages.error(
                            request,
                            f"حداکثر {variant.amount} عدد از این محصول موجود است."
                        )
                        return redirect(url)

                    shop.quantity += info
                    shop.save()

                else:

                    shop = Cart.objects.get(
                        user_id=request.user.id,
                        product_id=id
                    )

                    if shop.quantity + info > product.amount:
                        messages.error(
                            request,
                            f"حداکثر {product.amount} عدد از این محصول موجود است."
                        )
                        return redirect(url)

                    shop.quantity += info
                    shop.save()
            else:
                Cart.objects.create(user_id=request.user.id, product_id=
                id, variant_id=var_id, quantity=info)
            messages.success(request, "محصول با موفقیت به سبد خرید اضافه شد.")

    return redirect(url)


def remove_cart(request, id):
    url = request.META.get('HTTP_REFERER')
    cart_item = Cart.objects.get(id=id)
    if cart_item.course:
        CourseRegistration.objects.filter(user=request.user, course=cart_item.course).delete()
    cart_item.delete()
    return redirect(url)


def add_course_cart(request, id):
    course = get_object_or_404(Course, id=id)
    Cart.objects.get_or_create(user=request.user, course=course, defaults={"quantity": 1})
    return redirect("cart:cart_detail")


def add_single(request, id):
    url = request.META.get('HTTP_REFERER')
    cart = get_object_or_404(Cart, id=id, user=request.user)

    if cart.course:
        cart.quantity += 1
        cart.save()
        return redirect(url or 'cart:cart_detail')

    if cart.variant:
        available_stock = cart.variant.amount if cart.variant.amount is not None else 0
        if available_stock > cart.quantity:
            cart.quantity += 1
            cart.save()
        else:
            messages.error(request,
                           f"موجودی محصول '{cart.variant}' در انبار کافی نیست (حداکثر {available_stock} عدد).")

    elif cart.product:
        available_stock = cart.product.amount if cart.product.amount is not None else 0
        if available_stock > cart.quantity:
            cart.quantity += 1
            cart.save()
        else:
            messages.error(request,
                           f"موجودی محصول '{cart.product.name}' در انبار کافی نیست (حداکثر {available_stock} عدد).")

    return redirect(url or 'cart:cart_detail')


def remove_single(request, id):
    url = request.META.get('HTTP_REFERER', 'cart:cart_detail')
    cart = get_object_or_404(Cart, id=id, user=request.user)

    if cart.quantity <= 1:
        if cart.course:
            CourseRegistration.objects.filter(
                user=request.user,
                course=cart.course
            ).delete()
        cart.delete()
    else:
        cart.quantity -= 1
        cart.save()

    return redirect(url)
