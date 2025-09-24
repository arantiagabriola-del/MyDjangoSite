from django.urls import path
from . import views

urlpatterns = [
    path('', views.list_announcements, name='announcement_list'),
    path('<int:id>/', views.detail_announcement, name='announcement_detail'),
]
