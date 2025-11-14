from django.urls import path
from .views import (
    HomeProducts,
    ByCategory,
    ProductCreateView,
    ProductUpdateView,
    ProductDeleteView,
    login_view, user_logout
)

urlpatterns = [
    path('', HomeProducts.as_view(), name='home'),
    path('login/', login_view, name='login'),
    path('logout/', user_logout, name='logout'),

    path('category/<int:category_id>/', ByCategory.as_view(), name='category'),
    path('add/', ProductCreateView.as_view(), name='add_news'),
    path('edit/<int:pk>/', ProductUpdateView.as_view(), name='edit_news'),
    path('delete/<int:pk>/', ProductDeleteView.as_view(), name='delete_news'),
]
