from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect, get_object_or_404
from .models import *
from home.forms import *
from cart.models import *
from datetime import date
from django.contrib import messages
from django.db import IntegrityError
from blog.models import *


# Create your views here.

def home(request):
    products = Product.objects.all()[:3]

    courses = Course.objects.filter(is_active=True)[:3]

    gallery = Gallery.objects.all()[:4]
    # wrong
    coaches = CoachProfile.objects.all()[:3]
    blogs = PostBlog.objects.all()[:3]
    context = {
        'products': products,
        'courses': courses,
        'gallery': gallery,
        'coaches': coaches,
        'blogs': blogs,
    }

    return render(request, 'home/home.html', context)


def store(request):
    category = Category.objects.filter(sub_cat=False)
    return render(request, 'home/store.html', {'category': category})


def all_product(request, slug=None, id=None):
    products = Product.objects.all()
    category = Category.objects.filter(sub_cat=False)
    if slug and id:
        data = Category.objects.get(slug=slug, id=id)
        print(data.name)
        print(products.filter(category=data))
        products = products.filter(category=data)
    return render(request, 'home/products.html', {'products': products, 'category': category})


def product_details(request, id):
    product = Product.objects.get(id=id)
    similar = product.tags.similar_objects()[:3]
    comment_form = CommentForm()
    comment = Comment.objects.filter(product_id=id, is_reply=False)
    cart_form = CartForm()
    is_like = False
    if product.like.filter(id=request.user.id).exists():
        is_like = True
    is_dislike = False
    if product.dislike.filter(id=request.user.id).exists():
        is_dislike = True
    if product.status != 'None':
        if request.method == 'POST':
            variant = Variants.objects.filter(product_variant_id=id)
            var_id = request.POST.get('select')
            variants = Variants.objects.get(id=var_id)
        else:
            variant = Variants.objects.filter(product_variant_id=id)
            variants = Variants.objects.get(id=variant[0].id)
        return render(request, 'home/detail.html',
                      {'product': product, 'variant': variant, 'variants': variants, 'similar': similar,
                       'is_like': is_like, 'is_dislike': is_dislike, 'comment_form': comment_form, 'comment': comment,
                       'cart_form': cart_form})
    else:
        return render(request, 'home/detail.html',
                      {'product': product, 'similar': similar, 'is_like': is_like, 'is_dislike': is_dislike,
                       'comment_form': comment_form, 'comment': comment, 'cart_form': cart_form})


def product_like(request, id):
    url = request.META.get('HTTP_REFERER')
    product = Product.objects.get(id=id)
    if product.like.filter(id=request.user.id).exists():
        product.like.remove(request.user)
    else:
        product.like.add(request.user)
    return redirect(url)


def product_dislike(request, id):
    url = request.META.get('HTTP_REFERER')
    product = Product.objects.get(id=id)
    if product.dislike.filter(id=request.user.id).exists():
        product.dislike.remove(request.user)
    else:
        product.dislike.add(request.user)
    return redirect(url)


def product_comment(request, id):
    url = request.META.get('HTTP_REFERER')
    if request.method == 'POST':
        comment_form = CommentForm(request.POST)
        if comment_form.is_valid():
            data = comment_form.cleaned_data
            Comment.objects.create(
                comment=data['comment'],
                rate=data['rate'],
                user_id=request.user.id,
                product_id=id
            )
    return redirect(url)


def courses_list(request):
    courses = Course.objects.filter(is_active=True).select_related('coach', 'coach__user')
    return render(request, 'home/course_list.html', {'courses': courses})


def courses_detail(request, id):
    course = get_object_or_404(Course, id=id, is_active=True)
    return render(request, 'home/course_detail.html', {'course': course})


login_required(login_url='accounts:login')


def course_register(request, course_id):
    course = get_object_or_404(Course, id=course_id)

    if not course.registration_open:
        messages.error(request, "ثبت‌نام این دوره در حال حاضر بسته است یا دوره در حال برگزاری است.")
        return redirect('home:courses_detail', id=course.id)

    if request.method == 'POST':
        form = CourseRegistrationForm(request.POST)
        if form.is_valid():
            registration = form.save(commit=False)
            registration.user = request.user
            registration.course = course
            registration.status = 'INIT'
            if registration.date_of_birth:
                today = date.today()
                age = today.year - registration.date_of_birth.year - ((today.month, today.day) < (
                    registration.date_of_birth.month, registration.date_of_birth.day))
                if age < 4:
                    form.add_error('date_of_birth', "سن دانش‌آموز باید حداقل 4 سال باشد.")
                    return render(request, 'home/register_course.html', {'form': form, 'course': course})
            try:
                registration.save()
                return redirect('cart:add_course_cart', id=course.id)
            except IntegrityError:
                messages.error(request, "شما قبلاً در این دوره ثبت‌نام کرده‌اید.")
                return redirect('home:courses_list')

    else:
        initial_data = {}
        form = CourseRegistrationForm(initial=initial_data)

    return render(request, 'home/register_course.html', {'form': form, 'course': course})


def gallery(request):
    items = Gallery.objects.all()
    return render(request, 'home/gallery.html', {'items': items})
