from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
     path('api/tasks/', views.task_list, name='task_list'),
     path('api/tasks/<int:pk>/', views.task_detail, name='task_detail'),
     path('api/tasks/create/', views.task_create, name='task_create'),
     path('api/tasks/<int:pk>/update/', views.task_update, name='task_update'),
     path('api/tasks/<int:pk>/delete/',views.task_delete,name='task_delete'),
     path('tasks/', views.task_list_html, name='task_list_html'),
     path('tasks/create/', views.task_create_html, name='task_create_html'),
     path('tasks/update/<int:id>', views.task_update_html, name='task_update_html'),
     path('tasks/status/<str:status>/',views.task_filter_html,name='task_filter_html'),
]