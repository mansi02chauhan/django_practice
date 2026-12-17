from django.contrib.auth import login
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.views.decorators.cache import never_cache
from django.views.decorators.http import require_http_methods

from .forms import RegisterForm


# User Registration
@require_http_methods(["GET", "POST"])
def register_view(request):

    if request.method == "POST":

        form = RegisterForm(request.POST)

        if form.is_valid():

            user = form.save()

            login(request, user)

            return redirect("account_dashboard")

    else:

        form = RegisterForm()

    return render(
        request,
        "accounts/register.html",
        {"form": form}
    )


# Protected Dashboard
@never_cache  # always serve a fresh CSRF token so Logout never uses a stale one
@login_required
def dashboard_view(request):

    return render(
        request,
        "accounts/dashboard.html"
    )