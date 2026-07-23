from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from .models import User

@admin.register(User)
class UserAdmin(BaseUserAdmin):
    list_display = ['username', 'get_full_name', 'email', 'role', 'department', 'is_active_employee', 'date_joined']
    list_filter = ['role', 'is_active_employee', 'is_staff', 'department']
    search_fields = ['username', 'first_name', 'last_name', 'email', 'employee_id', 'phone']
    
    fieldsets = BaseUserAdmin.fieldsets + (
        ('معلومات الموظف', {
            'fields': ('role', 'phone', 'employee_id', 'department', 'hire_date', 'salary', 'is_active_employee', 'profile_picture', 'address', 'national_id')
        }),
    )
    
    add_fieldsets = BaseUserAdmin.add_fieldsets + (
        ('معلومات إضافية', {
            'fields': ('role', 'phone', 'employee_id', 'department')
        }),
    )