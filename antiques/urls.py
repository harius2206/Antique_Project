from django.urls import path
from . import views

urlpatterns = [
    path('exhibits/', views.exhibit_index, name='exhibit_index'),

    path('exhibits/create/', views.exhibit_create, name='exhibit_create'),
    path('exhibits/edit/<int:pk>/', views.exhibit_edit, name='exhibit_edit'),
    path('exhibits/delete/<int:pk>/', views.exhibit_delete, name='exhibit_delete'),
    path('about/', views.about, name='about'),

]