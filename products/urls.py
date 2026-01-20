from django.urls import path
from .views import ProductListCreateAPIView
urlpatterns = [
    path('api/',ProductListCreateAPIView.as_view(), name='product-list-create')
]
