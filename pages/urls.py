from django.urls import path
from . import views

urlpatterns = [
    path('', views.upload_file, name='upload_file'),
    path('dashboard/', views.dashboard, name='dashboard'),

]