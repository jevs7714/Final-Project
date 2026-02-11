from django.urls import path, include
from . import views

urlpatterns = [
    path('', views.home, name = 'home'),
    path('create_item/', views.create_item, name='create_item'),
    path('update/<str:item_id>/', views.update_item, name='update_item'),
    path('delete/<int:item_id>/', views.delete_item, name='delete_item'),
]
