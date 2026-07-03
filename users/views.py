from django.contrib.auth.models import User
from django.contrib.auth import authenticate
from rest_framework.decorators import api_view
from rest_framework.response import Response


# ---------------- REGISTER ----------------

@api_view(["POST"])
def register(request):

    name = request.data.get("name")
    username = request.data.get("username")
    password = request.data.get("password")

    # Check if username already exists
    if User.objects.filter(username=username).exists():
        return Response({
            "success": False,
            "message": "Username already exists!"
        })

    # Create new user
    User.objects.create_user(
        first_name=name,
        username=username,
        password=password
    )

    return Response({
        "success": True,
        "message": "Account Created Successfully!"
    })


# ---------------- LOGIN ----------------

@api_view(["POST"])
def login(request):

    username = request.data.get("username")
    password = request.data.get("password")

    user = authenticate(
        username=username,
        password=password
    )

    if user is not None:
        return Response({
            "success": True,
            "message": "Login Successful!"
        })

    return Response({
        "success": False,
        "message": "Invalid Username or Password!"
    })