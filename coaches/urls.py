from django.urls import path
from . import views

app_name = 'coaches'

urlpatterns = [
    path('coach_list/', views.coach_list, name='list'),
    path('coach_detail/<slug:slug>/', views.coach_detail, name='detail'),
]
