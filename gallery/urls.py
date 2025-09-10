
from django.urls import path
from . import views

urlpatterns = [
    path('', views.gallery_public, name='gallery_public'),          # sab ko dikhe
    path('dashboard/', views.user_dashboard, name='user_dashboard'),# user panel
    path('art/new/', views.art_create, name='art_create'),
    path('art/<int:pk>/', views.art_detail, name='art_detail'),
    path('art/<int:pk>/edit/', views.art_update, name='art_update'),
    path('art/<int:pk>/delete/', views.art_delete, name='art_delete'),

    # auth quick routes (optional simple)
    path('signup/', views.signup_view, name='signup'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
]

