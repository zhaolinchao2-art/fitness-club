from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    path('', views.membership_list, name='membership_list'),
    path('login/', auth_views.LoginView.as_view(template_name='memberships/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    path('create/', views.membership_create, name='membership_create'),
    path('<int:pk>/', views.membership_detail, name='membership_detail'),
    path('<int:pk>/edit/', views.membership_edit, name='membership_edit'),
    path('<int:pk>/delete/', views.membership_delete, name='membership_delete'),
]
