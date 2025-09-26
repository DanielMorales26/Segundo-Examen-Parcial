
from django.shortcuts import render, redirect
from .models import Video, Usuario
from .forms import VideoForm, UsuarioForm

def index(request):
    return render(request, 'cursos/index.html')

def lista_videos(request):
    videos = Video.objects.all()
    return render(request, 'cursos/videos.html', {'videos': videos})

def lista_usuarios(request):
    usuarios = Usuario.objects.all()
    return render(request, 'cursos/usuarios.html', {'usuarios': usuarios})

def creditos(request):
    return render(request, 'cursos/creditos.html')

def nuevo_video(request):
    if request.method == 'POST':
        form = VideoForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('lista_videos')
    else:
        form = VideoForm()
    return render(request, 'cursos/formulario.html', {'form': form, 'titulo': 'Nuevo Video'})

def nuevo_usuario(request):
    if request.method == 'POST':
        form = UsuarioForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('lista_usuarios')
    else:
        form = UsuarioForm()
    return render(request, 'cursos/formulario.html', {'form': form, 'titulo': 'Nuevo Usuario'})
