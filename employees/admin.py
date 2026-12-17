from django.contrib import admin  # Import Django admin
from .models import Employee  # Import Employee model


# Register Employee model
@admin.register(Employee)
class EmployeeAdmin(admin.ModelAdmin):

    # Display table columns
    list_display = (
        "id",
        "name",
        "email",
        "age",
        "department",
        "salary",
        "annual_salary",
        "joining_date",
        "is_active"
    )

    # Search records
    search_fields = (
        "name",
        "email",
        "department"
    )

    # Filter records
    list_filter = (
        "department",
        "is_active",
        "joining_date"
    )

    # Default sorting
    ordering = ("-id",)

    # Records per page
    list_per_page = 10

    # Edit directly from list
    list_editable = (
        "salary",
        "is_active"
    )

    # Clickable columns
    list_display_links = (
        "id",
        "name"
    )

    # Read-only fields
    readonly_fields = (
        "created_at",
        "updated_at"
    )

    # Date-based navigation
    date_hierarchy = "joining_date"

    # Group form fields
    fieldsets = (
        ("Personal Information", {
            "fields": (
                "name",
                "email",
                "age"
            )
        }),

        ("Job Information", {
            "fields": (
                "department",
                "salary",
                "joining_date",
                "is_active"
            )
        }),

        ("System Information", {
            "fields": (
                "created_at",
                "updated_at"
            )
        }),
    )

    # Register custom actions
    actions = [
        "activate_employees",
        "deactivate_employees"
    ]

    # Calculate annual salary
    @admin.display(description="Annual Salary")
    def annual_salary(self, obj):
        return obj.salary * 12

    # Activate multiple employees
    @admin.action(description="Activate selected employees")
    def activate_employees(self, request, queryset):

        updated = queryset.update(is_active=True)

        self.message_user(
            request,
            f"{updated} employees activated."
        )

    # Deactivate multiple employees
    @admin.action(description="Deactivate selected employees")
    def deactivate_employees(self, request, queryset):

        updated = queryset.update(is_active=False)

        self.message_user(
            request,
            f"{updated} employees deactivated."
        )