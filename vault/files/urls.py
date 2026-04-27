from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('upload/', views.upload_file, name='upload'),
    path('download/', views.download_file, name='download'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('about/', views.about, name='about'),
    path('api/check-uuid/', views.api_check_uuid, name='api_check_uuid'),
    path('api/cleanup/', views.cleanup_expired, name='cleanup'),
]