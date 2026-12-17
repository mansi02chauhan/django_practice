from django.urls import path
from django.contrib.auth import views as auth_views
from . import views


urlpatterns = [

    # Registration
    path(
        "register/",
        views.register_view,
        name="account_register"
    ),

    # Login
    path(
        "login/",
        auth_views.LoginView.as_view(
            template_name="accounts/login.html"
        ),
        name="account_login"
    ),

    # Logout
    path(
        "logout/",
        auth_views.LogoutView.as_view(),
        name="account_logout"
    ),

    # Dashboard
    path(
        "dashboard/",
        views.dashboard_view,
        name="account_dashboard"
    ),
]