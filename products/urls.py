from django.urls import path
from . import views

urlpatterns = [
    path('', views.product_list, name="product_list"),
    path('fetch/', views.fetch_pokemon, name="fetch_pokemon"),
    path('create/', views.product_create, name="product_create"),
    path('<int:pk>/', views.product_detail, name="product_detail"),  # ✅ nombre correcto
]
