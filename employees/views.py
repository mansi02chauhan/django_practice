import json

from django.core.exceptions import ValidationError
from django.db import IntegrityError
from django.http import HttpResponse, JsonResponse
from django.shortcuts import get_object_or_404
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_http_methods
from django.db.models import Sum, Avg, Min, Max, Count
from .models import Employee
from django.contrib.auth.decorators import (
    login_required,
    permission_required
)

FIELDS = ["name", "email", "age", "department", "salary", "joining_date", "is_active","phone_number"]


def home(request):
    return HttpResponse("Welcome to Employees App")


def parse_body(request):
    """Read the JSON request body; return None if it is invalid."""
    try:
        return json.loads(request.body or "{}")
    except json.JSONDecodeError:
        return None


def save_employee(employee, data):
    """Copy allowed fields from data onto employee, validate and save."""
    for field in FIELDS:
        if field in data:
            setattr(employee, field, data[field])
    try:
        employee.full_clean()  # checks required fields, types, unique email
        employee.save()
    except ValidationError as e:
        return JsonResponse({"errors": e.message_dict}, status=400)
    except IntegrityError:
        return JsonResponse({"error": "Integrity error"}, status=400)
    return None


# READ (all)
@login_required
@permission_required(
    "employees.view_employee",
    raise_exception=True
)
@require_http_methods(["GET"])
def employee_list(request):

    employees = Employee.objects.all()

    # Get query parameters
    department = request.GET.get("department")
    search = request.GET.get("search")
    min_salary = request.GET.get("min_salary")
    sort = request.GET.get("sort", "id")

    try:
        limit = int(request.GET.get("limit", 10))
        offset = int(request.GET.get("offset", 0))

        if limit <= 0 or limit > 100 or offset < 0:
            raise ValueError

    except ValueError:
        return JsonResponse(
            {"error": "Invalid limit or offset"},
            status=400
        )

    # Filter department
    if department:
        employees = employees.filter(
            department__iexact=department
        )

    # Search employee name
    if search:
        employees = employees.filter(
            name__icontains=search
        )

    # Filter minimum salary
    if min_salary:
        try:
            min_salary = int(min_salary)
        except ValueError:
            return JsonResponse(
                {"error": "Invalid salary"},
                status=400
            )

        employees = employees.filter(
            salary__gte=min_salary
        )

    # Allowed sorting fields
    allowed_sort = [
        "id", "-id",
        "name", "-name",
        "salary", "-salary",
        "age", "-age"
    ]

    if sort not in allowed_sort:
        return JsonResponse(
            {"error": "Invalid sorting field"},
            status=400
        )

    # Sorting
    employees = employees.order_by(sort, "id")

    # Pagination
    employees = employees[offset:offset + limit]

    return JsonResponse(
        list(employees.values()),
        safe=False
    )


# READ (one)
@login_required
@permission_required(
    "employees.view_employee",
    raise_exception=True
)
@require_http_methods(["GET"])
def employee_detail(request, id):
    employee = get_object_or_404(Employee.objects.values(), id=id)
    return JsonResponse(employee)


# STATISTICS
@require_http_methods(["GET"])
def employee_statistics(request):

    statistics = Employee.objects.aggregate(
        total_employees=Count("id"),
        total_salary=Sum("salary"),
        average_salary=Avg("salary"),
        minimum_salary=Min("salary"),
        maximum_salary=Max("salary")
    )

    department_statistics = (
        Employee.objects.values("department")
        .annotate(
            total_employees=Count("id"),
            average_salary=Avg("salary")
        )
        .order_by("department")
    )

    return JsonResponse({
        "statistics": statistics,
        "departments": list(department_statistics)
    })


# CREATE
@csrf_exempt  # practice API only; use proper auth/CSRF in real projects
@login_required
@permission_required(
    "employees.add_employee",
    raise_exception=True
)
@require_http_methods(["POST"])
def employee_create(request):
    data = parse_body(request)
    if data is None:
        return JsonResponse({"error": "Invalid JSON"}, status=400)

    employee = Employee()
    error = save_employee(employee, data)
    if error:
        return error
    return JsonResponse({"message": "Employee created", "id": employee.id}, status=201)


# UPDATE (partial updates allowed)
@csrf_exempt
@login_required
@permission_required(
    "employees.change_employee",
    raise_exception=True
)
@require_http_methods(["PUT", "PATCH"])
def employee_update(request, id):
    employee = get_object_or_404(Employee, id=id)
    data = parse_body(request)
    if data is None:
        return JsonResponse({"error": "Invalid JSON"}, status=400)

    error = save_employee(employee, data)
    if error:
        return error
    return JsonResponse({"message": "Employee updated"})


# DELETE
@csrf_exempt
@login_required
@permission_required(
    "employees.delete_employee",
    raise_exception=True
)
@require_http_methods(["DELETE"])
def employee_delete(request, id):
    employee = get_object_or_404(Employee, id=id)
    employee.delete()
    return JsonResponse({"message": "Employee deleted"})
