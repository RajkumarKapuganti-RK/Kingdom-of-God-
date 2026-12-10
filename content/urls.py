from django.urls import path
from . import views
urlpatterns = [
    path('', views.home, name='home'),
    path('articles/', views.article_list, name='article_list'),
    path('articles/<slug:slug>/', views.article_detail, name='article_detail'),
    path('announcements/', views.announcements, name='announcements'),
    path('gallery/', views.gallery, name='gallery'),
    path('gallery/<slug:slug>/', views.album_detail, name='album_detail'),
    path('videos/', views.video_gallery, name='videos'),
    path('contact/', views.contact, name='contact'),
    path('robots.txt', views.robots, name='robots'),
    path('<slug:slug>/', views.page_detail, name='page_detail'),
]
