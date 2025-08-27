from django.contrib import admin
from django.urls import path
from webcamapp import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.index, name='index'),
    path('video_feed/', views.video_feed, name='video_feed'),
    path('emotion_count_feed/', views.emotion_count_feed, name='emotion_count_feed'),
    path('toggle_camera/', views.toggle_camera, name='toggle_camera'),

]
