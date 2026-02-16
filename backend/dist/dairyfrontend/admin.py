from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User


class CustomUserAdmin(UserAdmin):
    model = User
    list_display = ('id', 'email', 'phone', 'is_staff')
    ordering = ('email',)
    fieldsets = (
        (None, {'fields': ('email', 'phone', 'password')}),
        ('OTP Info', {'fields': ('otp', 'otp_created_at')}),
        ('Permissions', {'fields': ('is_staff', 'is_superuser')}),
    )

    add_fieldsets = (
        (None, {
            'classes': ('wide',),
            'fields': ('email', 'phone', 'password1', 'password2'),
        }),
    )


admin.site.register(User, CustomUserAdmin)
