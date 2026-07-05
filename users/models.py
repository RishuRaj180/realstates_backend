from django.db import models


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