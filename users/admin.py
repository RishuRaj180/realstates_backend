from django.contrib import admin
from .models import Property, Visitor, UserProfile, PropertyVisit


admin.site.register(Property)
admin.site.register(Visitor)
admin.site.register(UserProfile)
admin.site.register(PropertyVisit)