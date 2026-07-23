from django.db import models
from django.conf import settings

class RoomBooking(models.Model):
    """نموذج حجز الغرفة"""
    
    STATUS_CHOICES = [
        ('pending', 'قيد الانتظار'),
        ('confirmed', 'مؤكد'),
        ('checked_in', 'تم تسجيل الدخول'),
        ('checked_out', 'تم تسجيل الخروج'),
        ('cancelled', 'ملغي'),
        ('no_show', 'لم يحضر'),
    ]
    
    PAYMENT_STATUS_CHOICES = [
        ('pending', 'قيد الانتظار'),
        ('partial', 'دفع جزئي'),
        ('paid', 'مدفوع'),
        ('refunded', 'مسترد'),
    ]
    
    # معلومات الحجز
    booking_number = models.CharField('رقم الحجز', max_length=20, unique=True, blank=True)
    room = models.ForeignKey('hotels.Room', on_delete=models.PROTECT, related_name='bookings', verbose_name='الغرفة')
    
    # معلومات النزيل
    guest_name = models.CharField('اسم النزيل', max_length=200)
    guest_email = models.EmailField('البريد الإلكتروني')
    guest_phone = models.CharField('رقم الهاتف', max_length=20)
    guest_national_id = models.CharField('الرقم القومي', max_length=14, blank=True, null=True)
    number_of_guests = models.IntegerField('عدد النزلاء', default=1)
    
    # التواريخ
    check_in_date = models.DateField('تاريخ تسجيل الدخول')
    check_out_date = models.DateField('تاريخ تسجيل الخروج')
    actual_check_in = models.DateTimeField('الدخول الفعلي', blank=True, null=True)
    actual_check_out = models.DateTimeField('الخروج الفعلي', blank=True, null=True)
    
    # المالية
    total_nights = models.IntegerField('عدد الليالي', default=1)
    price_per_night = models.DecimalField('السعر لليلة', max_digits=10, decimal_places=2)
    total_amount = models.DecimalField('المبلغ الإجمالي', max_digits=10, decimal_places=2)
    paid_amount = models.DecimalField('المبلغ المدفوع', max_digits=10, decimal_places=2, default=0)
    discount = models.DecimalField('الخصم', max_digits=10, decimal_places=2, default=0)
    
    # الحالة
    status = models.CharField('الحالة', max_length=20, choices=STATUS_CHOICES, default='pending')
    payment_status = models.CharField('حالة الدفع', max_length=20, choices=PAYMENT_STATUS_CHOICES, default='pending')
    
    # معلومات إضافية
    special_requests = models.TextField('طلبات خاصة', blank=True, null=True)
    notes = models.TextField('ملاحظات', blank=True, null=True)
    
    # المستخدم المسؤول
    created_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True, related_name='room_bookings_created', verbose_name='تم الإنشاء بواسطة')
    
    created_at = models.DateTimeField('تاريخ الإنشاء', auto_now_add=True)
    updated_at = models.DateTimeField('تاريخ التحديث', auto_now=True)
    
    class Meta:
        verbose_name = 'حجز غرفة'
        verbose_name_plural = 'حجوزات الغرف'
        ordering = ['-created_at']
    
    def __str__(self):
        return f"حجز {self.booking_number} - {self.guest_name}"
    
    def save(self, *args, **kwargs):
        if not self.booking_number:
            import random
            self.booking_number = f"RB{random.randint(100000, 999999)}"
        
        # حساب عدد الليالي
        if self.check_in_date and self.check_out_date:
            self.total_nights = (self.check_out_date - self.check_in_date).days
        
        # حساب المبلغ الإجمالي
        if self.total_nights and self.price_per_night:
            self.total_amount = (self.total_nights * self.price_per_night) - self.discount
        
        super().save(*args, **kwargs)
    
    def remaining_amount(self):
        return self.total_amount - self.paid_amount


class TableReservation(models.Model):
    """نموذج حجز الطاولة"""
    
    STATUS_CHOICES = [
        ('pending', 'قيد الانتظار'),
        ('confirmed', 'مؤكد'),
        ('seated', 'جالس'),
        ('completed', 'مكتمل'),
        ('cancelled', 'ملغي'),
        ('no_show', 'لم يحضر'),
    ]
    
    # معلومات الحجز
    reservation_number = models.CharField('رقم الحجز', max_length=20, unique=True, blank=True)
    table = models.ForeignKey('restaurants.Table', on_delete=models.PROTECT, related_name='reservations', verbose_name='الطاولة')
    
    # معلومات العميل
    customer_name = models.CharField('اسم العميل', max_length=200)
    customer_phone = models.CharField('رقم الهاتف', max_length=20)
    customer_email = models.EmailField('البريد الإلكتروني', blank=True, null=True)
    number_of_guests = models.IntegerField('عدد الضيوف')
    
    # التاريخ والوقت
    reservation_date = models.DateField('تاريخ الحجز')
    reservation_time = models.TimeField('وقت الحجز')
    duration = models.IntegerField('المدة (بالساعات)', default=2)
    
    # الحالة
    status = models.CharField('الحالة', max_length=20, choices=STATUS_CHOICES, default='pending')
    
    # معلومات إضافية
    special_requests = models.TextField('طلبات خاصة', blank=True, null=True)
    notes = models.TextField('ملاحظات', blank=True, null=True)
    
    # المستخدم المسؤول
    created_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True, related_name='table_reservations_created', verbose_name='تم الإنشاء بواسطة')
    
    created_at = models.DateTimeField('تاريخ الإنشاء', auto_now_add=True)
    updated_at = models.DateTimeField('تاريخ التحديث', auto_now=True)
    
    class Meta:
        verbose_name = 'حجز طاولة'
        verbose_name_plural = 'حجوزات الطاولات'
        ordering = ['-reservation_date', '-reservation_time']
    
    def __str__(self):
        return f"حجز {self.reservation_number} - {self.customer_name}"
    
    def save(self, *args, **kwargs):
        if not self.reservation_number:
            import random
            self.reservation_number = f"TR{random.randint(100000, 999999)}"
        super().save(*args, **kwargs)