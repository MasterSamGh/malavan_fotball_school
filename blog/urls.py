from django.urls import path
from . import views

app_name = 'blog'

urlpatterns = [
    path('post_show/', views.post_show, name='post_show'),
    path('details/<int:id>/', views.post_details, name='post_detail'),
]