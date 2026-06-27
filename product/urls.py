from django.urls import path
from product.views import ProductListAPIView, ProductCreateAPIView, ProductRetrieveAPIView, \
    ProductRetrieveUpdateAPIView, ProductDeleteAPIView

urlpatterns = [
    path('get/', ProductListAPIView.as_view()),
    path('post/', ProductCreateAPIView.as_view()),
    path('retrieve/<int:pk>/', ProductRetrieveAPIView.as_view()),
    path('put/<int:pk>/', ProductRetrieveUpdateAPIView.as_view()),
    path('delete/<int:pk>/', ProductDeleteAPIView.as_view()),
]