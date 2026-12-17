from django.http import HttpResponse, JsonResponse


# Department home page
def home(request):
    return HttpResponse("Welcome to Departments App")


# Display department list
def department_list(request):

    departments = [
        {"id": 1, "name": "IT"},
        {"id": 2, "name": "HR"},
        {"id": 3, "name": "Finance"}
    ]

    return JsonResponse(departments, safe=False)