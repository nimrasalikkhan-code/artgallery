from django.shortcuts import render , redirect, get_object_or_404
from django.contrib.auth import login, logout ,authenticate
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm,AuthenticationForm
from django.core.exceptions import PermissionDenied
from .models import artwork
from .forms import artworkform

# Create your views here.
def gallery_public(request):
    art = artwork.objects.select_related('owner').all()
    return render(request,'public.html' ,{"art": art})


def user_dashboard(request):
    art = artwork.objects.filter(owner = request.user)
    return render(request,'dashboard.html',{"arts":art})


def art_create(request):
    if request.method == 'POST':
        form = artworkform(request.POST, request.FILES)
        if form.is_valid():
            art = form.save(commit=False)
            art.owner = request.user
            art.save()
            return redirect('user_dashboard')
    else:
        form = artworkform()
    return render(request,'form.html',{"form":form , 'mode':'create'})


def art_delete(request,pk):
    art = get_object_or_404(artwork,pk=pk)
    if art.owner != request.user:
        raise PermissionDenied("you can not delete this artwork")
    if request.method == 'POST':
        art.delete()
        return redirect("user_dashboard")
    return render(request,'delete.html', {"art":art})


def art_detail(request,pk):
    art = get_object_or_404(artwork,pk=pk)
    return render (request,'detail.html',{"art":art})


def art_update(request,pk):
    art = get_object_or_404(artwork,pk=pk)
    if art.owner != request.user :
        raise PermissionDenied("you cannot edit this artwork")
    if request.method == 'POST':
        form = artworkform(request.POST, request.FILES, instance=art)
        if form.is_valid():
            form.save()
            return redirect("user_dashboard")
    else:
        form = artworkform(instance=art)
    return render(request,"update.html" ,{"form":form})


def signup_view(request): 
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request,user)
            return redirect("user_dashboard")
    else:
        form = UserCreationForm()
    return render(request, 'auth/signup.html', {'form': form})


def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request,user)
            return redirect("user_dashboard")
    else:
        form = AuthenticationForm()
    return render(request, 'auth/login.html', {'form': form})


def logout_view(request):
    logout(request)
    return redirect("gallery_public")