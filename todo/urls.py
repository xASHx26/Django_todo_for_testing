from django.urls import path
from . import views

urlpatterns = [
    path('', views.home,name="home"),
    path('todos/', views.getall),
    path('todos/status_false/', views.get_status),
    path('todos/status_true/', views.completed_task),
    path('todos/done/<int:pk>/', views.done,name='done'),
    path('todos/undone/<int:pk>/', views.undone,name='undone'),
    path('todos/delete/<int:pk>/', views.delete, name='delete'),
    path('todos/add/', views.add, name='add'),
    path('todos/edit/<int:pk>/',views.edit,name='edit')
]
