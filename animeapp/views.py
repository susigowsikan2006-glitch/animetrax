from django.shortcuts import render

# Create your views here.
from django.shortcuts import render, redirect
from django.contrib.auth.views import LoginView
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import logout, login
from django.contrib.auth.decorators import login_required
from django.views.generic import FormView
from django.urls import reverse_lazy
from .models import AnimeItem

# 1. Custom Core Login Configuration View
class AnimeLoginView(LoginView):
    template_name = 'animeapp/login.html'
    def get_success_url(self):
        return reverse_lazy('otaku-dashboard')

# 2. Dynamic User Profile Generation View (Register)
class AnimeRegisterView(FormView):
    template_name = 'animeapp/register.html'
    form_class = UserCreationForm
    success_url = reverse_lazy('otaku-dashboard')

    def form_valid(self, form):
        user = form.save()
        if user is not None:
            login(self.request, user)
        return super(AnimeRegisterView, self).form_valid(form)

def logout_session(request):
    logout(request)
    return redirect('login')

# --- ANIME CRUD METRICS IMPLEMENTATION ---

# READ ALL & CREATE NEW ENTRY
@login_required(login_url='login')
def otaku_dashboard(request):
    if request.method == 'POST':
        title = request.POST.get('title')
        c_type = request.POST.get('content_type')
        ep = request.POST.get('episode')
        notes = request.POST.get('notes')
        poster = request.FILES.get('poster')  # Catching image file stream logic
        
        if title:
            AnimeItem.objects.create(
                user=request.user, title=title, content_type=c_type, 
                current_episode=int(ep) if ep else 1, notes=notes, poster=poster
            )
            return redirect('otaku-dashboard')

    items = AnimeItem.objects.filter(user=request.user).order_by('-created_at')
    return render(request, 'animeapp/index.html', {'items': items})

# UPDATE (Modify Current Progression Value)
@login_required(login_url='login')
def update_anime(request, pk):
    item = AnimeItem.objects.get(id=pk, user=request.user)
    if request.method == 'POST':
        item.current_episode = request.POST.get('episode')
        item.notes = request.POST.get('notes')
        item.save()
        return redirect('otaku-dashboard')
    return render(request, 'animeapp/update.html', {'item': item})

# DELETE (Purge Entry Node)
@login_required(login_url='login')
def delete_anime(request, pk):
    item = AnimeItem.objects.get(id=pk, user=request.user)
    item.delete()
    return redirect('otaku-dashboard')