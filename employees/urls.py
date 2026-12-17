from django.urls import path
from . import views

urlpatterns = [
    path("", views.home),
    path("list/", views.employee_list),                  # Read all
    path("create/", views.employee_create),              # Create
    path("statistics/", views.employee_statistics),      # Statistics
    path("<int:id>/", views.employee_detail),            # Read one
    path("update/<int:id>/", views.employee_update),     # Update
    path("delete/<int:id>/", views.employee_delete),     # Delete
]
