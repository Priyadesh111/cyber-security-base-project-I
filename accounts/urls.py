from django.urls import path
from django.contrib.auth import views as auth_views
from .views import register, student_login, dashboard

urlpatterns = [
    path("register/", register, name="register"),
    path("login/", student_login, name="login"),
    path("dashboard/", dashboard, name="dashboard"),
    path("logout/", auth_views.LogoutView.as_view(), name="logout"),
]