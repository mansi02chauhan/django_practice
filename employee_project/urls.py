from django.contrib import admin
from django.urls import path, include
from django.http import HttpResponse


# Project home page
def home(request):
    return HttpResponse("Employee Management System")


urlpatterns = [
    path("admin/", admin.site.urls),

    path("", home),

    path("employees/", include("employees.urls")),

    path("departments/", include("departments.urls")),

    path("accounts/", include("accounts.urls")),
]

# Admin site customization
admin.site.site_header = "Employee Management System"

admin.site.site_title = "Employee Admin"

admin.site.index_title = "Employee Management Dashboard"