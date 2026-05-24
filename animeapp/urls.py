from django.urls import path
from . import views
from .views import AnimeLoginView, AnimeRegisterView

urlpatterns = [
    path('login/', AnimeLoginView.as_view(), name='login'),
    path('logout/', views.logout_session, name='logout'),
    path('register/', AnimeRegisterView.as_view(), name='register'),
    path('', views.otaku_dashboard, name='otaku-dashboard'),
    path('update/<int:pk>/', views.update_anime, name='update-anime'),
    path('delete/<int:pk>/', views.delete_anime, name='delete-anime'),
]