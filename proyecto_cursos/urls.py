
from django.contrib import admin
from django.urls import path
from cursos import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.index, name='index'),
    path('videos/', views.lista_videos, name='lista_videos'),
    path('usuarios/', views.lista_usuarios, name='lista_usuarios'),
    path('creditos/', views.creditos, name='creditos'),
    path('videos/nuevo/', views.nuevo_video, name='nuevo_video'),
    path('usuarios/nuevo/', views.nuevo_usuario, name='nuevo_usuario'),
]
