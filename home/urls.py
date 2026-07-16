from django.urls import path
from . import views

app_name = 'home'

urlpatterns = [
    path('', views.home, name='home'),
    path('store/', views.store, name='store'),
    path('products', views.all_product, name='product'),
    path('details/<int:id>/', views.product_details, name='detail'),
    path('category/<slug>/<int:id>/', views.all_product, name='category'),
    path('like/<int:id>/', views.product_like, name='product_like'),
    path('dislike/<int:id>/', views.product_dislike, name='product_dislike'),
    path('comment/<int:id>/', views.product_comment, name='product_comment'),
    path('courses_list/', views.courses_list, name='courses_list'),
    path('courses_detail/<int:id>', views.courses_detail, name='courses_detail'),
    path('course_register/<int:course_id>', views.course_register, name='courses_register'),
    path('gallery/', views.gallery,name='gallery')
]
