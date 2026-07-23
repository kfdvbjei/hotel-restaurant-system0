from django.db import models
from django.contrib.auth.models import AbstractUser

class User(AbstractUser):
    """Custom User Model - نموذج المستخدم المخصص"""
    
    ROLE_CHOICES = [
        ('admin', 'مدير النظام'),
        ('manager', 'مدير عام'),
        ('receptionist', 'موظف استقبال'),
        ('restaurant_manager', 'مدير مطعم'),
        ('waiter', 'نادل'),
        ('chef', 'طاهي'),
        ('housekeeping', 'خدمة الغرف'),
        ('accountant', 'محاسب'),
    ]
    
    role = models.CharField('الوظيفة', max_length=50, choices=ROLE_CHOICES, default='receptionist')
    phone = models.CharField('رقم الهاتف', max_length=20, blank=True, null=True)
    employee_id = models.CharField('رقم الموظف', max_length=20, unique=True, blank=True, null=True)
    department = models.CharField('القسم', max_length=100, blank=True, null=True)
    hire_date = models.DateField('تاريخ التوظيف', blank=True, null=True)
    salary = models.DecimalField('الراتب', max_digits=10, decimal_places=2, blank=True, null=True)
    is_active_employee = models.BooleanField('موظف نشط', default=True)
    profile_picture = models.ImageField('صورة الملف الشخصي', upload_to='users/profiles/', blank=True, null=True)
    address = models.TextField('العنوان', blank=True, null=True)
    national_id = models.CharField('الرقم القومي', max_length=14, blank=True, null=True)
    created_at = models.DateTimeField('تاريخ الإنشاء', auto_now_add=True)
    updated_at = models.DateTimeField('تاريخ التحديث', auto_now=True)
    
    class Meta:
        verbose_name = 'مستخدم'
        verbose_name_plural = 'المستخدمون'
        ordering = ['-date_joined']
    
    def __str__(self):
        return f"{self.get_full_name()} ({self.get_role_display()})"
    
    def get_full_name(self):
        return f"{self.first_name} {self.last_name}" if self.first_name else self.username