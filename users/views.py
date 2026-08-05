from django.contrib.auth.models import User
from django.contrib.auth import authenticate
from django.shortcuts import get_object_or_404
from django.db.models import Q
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Property, Visitor, UserProfile, PropertyVisit


# ---------------- REGISTER ----------------

@api_view(["POST"])
def register(request):

    name = request.data.get("name")
    username = request.data.get("username")
    email = request.data.get("email")
    mobile = request.data.get("mobile")
    state = request.data.get("state")
    city = request.data.get("city")
    gender = request.data.get("gender")
    password = request.data.get("password")

    if User.objects.filter(username=username).exists():
        return Response({
            "success": False,
            "message": "Username already exists!"
        })

    if UserProfile.objects.filter(email=email).exists():
        return Response({
            "success": False,
            "message": "Email already exists!"
        })

    user = User.objects.create_user(
        first_name=name,
        username=username,
        password=password,
        email=email
    )

    UserProfile.objects.create(
        user=user,
        email=email,
        mobile=mobile,
        state=state,
        city=city,
        gender=gender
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

    print("Username:", username)
    print("Password:", password)

    user = authenticate(
        username=username,
        password=password
    )

    if user is not None:

        print("LOGIN SUCCESS:", user.username)

        visitor = Visitor.objects.create(user=user)

        print("VISITOR SAVED:", visitor.id)

        return Response({
            "success": True,
            "message": "Login Successful!"
        })

    print("LOGIN FAILED")

    return Response({
        "success": False,
        "message": "Invalid Username or Password!"
    })


# ---------------- GET ALL PROPERTIES ----------------

@api_view(["GET"])
def get_properties(request):

    search = request.GET.get("search", "")
    location = request.GET.get("location", "")
    property_type = request.GET.get("property_type", "")
    price_range = request.GET.get("price_range", "")

    properties = Property.objects.all()

    # Search by Title, Location or Property Type
    if search:
        properties = properties.filter(
            Q(title__icontains=search) |
            Q(location__icontains=search) |
            Q(property_type__icontains=search)
        )

    # Filter by Location
    if location:
        properties = properties.filter(location=location)

    # Filter by Property Type
    if property_type:
        properties = properties.filter(property_type=property_type)

    # Filter by Price
    if price_range == "below50":
        properties = properties.filter(price__lt=5000000)

    elif price_range == "50to100":
        properties = properties.filter(
            price__gte=5000000,
            price__lte=10000000
        )

    elif price_range == "100to200":
        properties = properties.filter(
            price__gte=10000000,
            price__lte=20000000
        )

    elif price_range == "above200":
        properties = properties.filter(price__gt=20000000)

    data = []

    for property in properties:
        data.append({
            "id": property.id,
            "title": property.title,
            "price": property.price,
            "location": property.location,
            "description": property.description,
            "image": property.image,
            "property_type": property.property_type,
            "bedrooms": property.bedrooms,
            "bathrooms": property.bathrooms,
        })

    return Response({
        "success": True,
        "properties": data
    })


# ---------------- GET SINGLE PROPERTY ----------------

@api_view(["GET"])
def get_property(request, id):

    property = get_object_or_404(Property, id=id)

    data = {
        "id": property.id,
        "title": property.title,
        "price": property.price,
        "location": property.location,
        "description": property.description,
        "image": property.image,
        "property_type": property.property_type,
        "bedrooms": property.bedrooms,
        "bathrooms": property.bathrooms,
    }

    return Response({
        "success": True,
        "property": data
    })
    
    # ---------------- GET USER PROFILE ----------------

@api_view(["POST"])
def profile(request):

    username = request.data.get("username")

    try:
        user = User.objects.get(username=username)
        profile = UserProfile.objects.get(user=user)

        return Response({
            "success": True,
            "user": {
                "name": user.first_name,
                "username": user.username,
                "email": profile.email,
                "mobile": profile.mobile,
                "state": profile.state,
                "city": profile.city,
                "gender": profile.gender,
            }
        })

    except User.DoesNotExist:
        return Response({
            "success": False,
            "message": "User not found!"
        })

    except UserProfile.DoesNotExist:
        return Response({
            "success": False,
            "message": "Profile not found!"
        })
    

# ---------------- UPDATE PROFILE ----------------

@api_view(["POST"])
def update_profile(request):

    username = request.data.get("username")

    try:
        user = User.objects.get(username=username)
        user_profile = UserProfile.objects.get(user=user)

        user.first_name = request.data.get("name")
        user.email = request.data.get("email")

        user_profile.email = request.data.get("email")
        user_profile.mobile = request.data.get("mobile")
        user_profile.state = request.data.get("state")
        user_profile.city = request.data.get("city")
        user_profile.gender = request.data.get("gender")

        user.save()
        user_profile.save()

        return Response({
            "success": True,
            "message": "Profile Updated Successfully!"
        })

    except User.DoesNotExist:
        return Response({
            "success": False,
            "message": "User not found!"
        })

    except UserProfile.DoesNotExist:
        return Response({
            "success": False,
            "message": "Profile not found!"
        })
        

# ---------------- CHANGE PASSWORD ----------------

@api_view(["POST"])
def change_password(request):

    username = request.data.get("username")
    current_password = request.data.get("current_password")
    new_password = request.data.get("new_password")

    try:

        user = User.objects.get(username=username)

        # Check current password
        if not user.check_password(current_password):
            return Response({
                "success": False,
                "message": "Current Password is Incorrect!"
            })

        # Check if new password is empty
        if not new_password:
            return Response({
                "success": False,
                "message": "New Password is Required!"
            })

        # Minimum password length
        if len(new_password) < 6:
            return Response({
                "success": False,
                "message": "Password must be at least 6 characters!"
            })

        # Don't allow same password
        if user.check_password(new_password):
            return Response({
                "success": False,
                "message": "New Password cannot be the same as Current Password!"
            })

        # Save new password
        user.set_password(new_password)
        user.save()

        return Response({
            "success": True,
            "message": "Password Changed Successfully!"
        })

    except User.DoesNotExist:

        return Response({
            "success": False,
            "message": "User Not Found!"
        })
        
# ---------------- BOOK PROPERTY VISIT ----------------

@api_view(["POST"])
def book_visit(request):

    username = request.data.get("username")
    property_id = request.data.get("property_id")
    full_name = request.data.get("full_name")
    mobile = request.data.get("mobile")
    visit_date = request.data.get("visit_date")
    visit_time = request.data.get("visit_time")
    message = request.data.get("message")

    try:

        user = User.objects.get(username=username)
        property = Property.objects.get(id=property_id)

        # Prevent duplicate booking
        if PropertyVisit.objects.filter(
            user=user,
            property=property
        ).exists():

            return Response({
                "success": False,
                "message": "You have already booked a visit for this property!"
            })

        PropertyVisit.objects.create(
            user=user,
            property=property,
            full_name=full_name,
            mobile=mobile,
            visit_date=visit_date,
            visit_time=visit_time,
            message=message
        )

        return Response({
            "success": True,
            "message": "Visit Booked Successfully!"
        })

    except User.DoesNotExist:

        return Response({
            "success": False,
            "message": "User Not Found!"
        })

    except Property.DoesNotExist:

        return Response({
            "success": False,
            "message": "Property Not Found!"
        })
        
@api_view(["POST"])
def my_bookings(request):

    username = request.data.get("username")

    try:

        user = User.objects.get(username=username)

        bookings = PropertyVisit.objects.filter(user=user)

        data = []

        for booking in bookings:

            data.append({
                "id": booking.id,
                "property_title": booking.property.title,
                "property_image": booking.property.image,
                "location": booking.property.location,
                "price": booking.property.price,
                "visit_date": booking.visit_date,
                "visit_time": booking.visit_time,
                "message": booking.message,
                "booked_at": booking.booked_at,
            })

        return Response({
            "success": True,
            "bookings": data
        })

    except User.DoesNotExist:

        return Response({
            "success": False,
            "message": "User Not Found!"
        })
        
@api_view(["POST"])
def cancel_booking(request):

    booking_id = request.data.get("booking_id")

    try:

        booking = PropertyVisit.objects.get(id=booking_id)

        booking.delete()

        return Response({
            "success": True,
            "message": "Booking cancelled successfully!"
        })

    except PropertyVisit.DoesNotExist:

        return Response({
            "success": False,
            "message": "Booking not found!"
        })