from django.db import models
from django.contrib.auth.models import User

class Property(models.Model):
    PROPERTY_TYPES = [
    ("House", "House"),
    ("Apartment", "Apartment"),
    ("Villa", "Villa"),
    ("Land", "Land"),
    ("Bungalow", "Bungalow"),
    ("Penthouse", "Penthouse"),
    ("Farm House", "Farm House"),
]

    title = models.CharField(max_length=200)

    price = models.IntegerField()

    location = models.CharField(max_length=200)

    description = models.TextField()

    image = models.URLField()

    property_type = models.CharField(
        max_length=20,
        choices=PROPERTY_TYPES
    )

    bedrooms = models.IntegerField()

    bathrooms = models.IntegerField()

    def __str__(self):
        return self.title

class Visitor(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    login_time = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} - {self.login_time}"
    
class UserProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)

    mobile = models.CharField(max_length=10)
    email = models.EmailField(unique=True)
    state = models.CharField(max_length=100)
    city = models.CharField(max_length=100)

    GENDER_CHOICES = [
        ("Male", "Male"),
        ("Female", "Female"),
    ]

    gender = models.CharField(
        max_length=10,
        choices=GENDER_CHOICES
    )

    def __str__(self):
        return self.user.username
    
class PropertyVisit(models.Model):

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    property = models.ForeignKey(
        Property,
        on_delete=models.CASCADE
    )

    full_name = models.CharField(max_length=100)

    mobile = models.CharField(max_length=10)

    visit_date = models.DateField()

    visit_time = models.TimeField()

    message = models.TextField(
        blank=True,
        null=True
    )

    booked_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return f"{self.full_name} - {self.property.title}"