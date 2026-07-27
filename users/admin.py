from django.contrib import admin
from .models import Property, Visitor, UserProfile

admin.site.register(Property)
admin.site.register(UserProfile)

@admin.register(Visitor)
class VisitorAdmin(admin.ModelAdmin):
    list_display = (
        "username",
        "full_name",
        "mobile_number",
        "login_time",
    )

    def username(self, obj):
        return obj.user.username

    def full_name(self, obj):
        return obj.user.first_name

    def mobile_number(self, obj):
        return obj.user.userprofile.mobile

    username.short_description = "Username"
    full_name.short_description = "Name"
    mobile_number.short_description = "Mobile Number"