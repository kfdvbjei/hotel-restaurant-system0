from django.db import models
from django.conf import settings

class Order(models.Model):
    """نموذج الطلب"""
    
    STATUS_CHOICES = [
        ('pending', 'قيد الانتظار'),
        ('confirmed', 'مؤكد'),
        ('preparing', 'قيد التحضير'),
        ('ready', 'جاهز'),
        ('served', 'تم التقديم'),
        ('completed', 'مكتمل'),
        ('cancelled', 'ملغي'),
    ]
    
    PAYMENT_STATUS_CHOICES = [
        ('pending', 'قيد الانتظار'),
        ('paid', 'مدفوع'),
        ('refunded', 'مسترد'),
    ]
    
    ORDER_TYPE_CHOICES = [
        ('dine_in', 'تناول في المطعم'),
        ('room_service', 'خدمة الغرف'),
        ('takeaway', 'طلب خارجي'),
    ]
    
    # معلومات الطلب
    order_number = models.CharField('رقم الطلب', max_length=20, unique=True, blank=True)
    table_reservation = models.ForeignKey('bookings.TableReservation', on_delete=models.SET_NULL, null=True, blank=True, related_name='orders', verbose_name='حجز الطاولة')
    room_booking = models.ForeignKey('bookings.RoomBooking', on_delete=models.SET_NULL, null=True, blank=True, related_name='orders', verbose_name='حجز الغرفة')
    
    order_type = models.CharField('نوع الطلب', max_length=20, choices=ORDER_TYPE_CHOICES, default='dine_in')
    
    # معلومات العميل
    customer_name = models.CharField('اسم العميل', max_length=200)
    customer_phone = models.CharField('رقم الهاتف', max_length=20, blank=True, null=True)
    customer_room = models.CharField('رقم الغرفة', max_length=10, blank=True, null=True)
    
    # المالية
    subtotal = models.DecimalField('المجموع الفرعي', max_digits=10, decimal_places=2, default=0)
    tax = models.DecimalField('الضريبة', max_digits=10, decimal_places=2, default=0)
    service_charge = models.DecimalField('رسوم الخدمة', max_digits=10, decimal_places=2, default=0)
    discount = models.DecimalField('الخصم', max_digits=10, decimal_places=2, default=0)
    total_amount = models.DecimalField('المبلغ الإجمالي', max_digits=10, decimal_places=2, default=0)
    
    # الحالة
    status = models.CharField('الحالة', max_length=20, choices=STATUS_CHOICES, default='pending')
    payment_status = models.CharField('حالة الدفع', max_length=20, choices=PAYMENT_STATUS_CHOICES, default='pending')
    
    # معلومات إضافية
    special_instructions = models.TextField('تعليمات خاصة', blank=True, null=True)
    notes = models.TextField('ملاحظات', blank=True, null=True)
    
    # المستخدم المسؤول
    created_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True, related_name='orders_created', verbose_name='تم الإنشاء بواسطة')
    waiter = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True, related_name='orders_served', verbose_name='النادل')
    
    created_at = models.DateTimeField('تاريخ الإنشاء', auto_now_add=True)
    updated_at = models.DateTimeField('تاريخ التحديث', auto_now=True)
    
    class Meta:
        verbose_name = 'طلب'
        verbose_name_plural = 'الطلبات'
        ordering = ['-created_at']
    
    def __str__(self):
        return f"طلب {self.order_number} - {self.customer_name}"
    
    def save(self, *args, **kwargs):
        if not self.order_number:
            import random
            self.order_number = f"ORD{random.randint(100000, 999999)}"
        
        # حساب المبلغ الإجمالي
        self.total_amount = self.subtotal + self.tax + self.service_charge - self.discount
        
        super().save(*args, **kwargs)


class OrderItem(models.Model):
    """نموذج عنصر الطلب"""
    
    STATUS_CHOICES = [
        ('pending', 'قيد الانتظار'),
        ('preparing', 'قيد التحضير'),
        ('ready', 'جاهز'),
        ('served', 'تم التقديم'),
        ('cancelled', 'ملغي'),
    ]
    
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name='items', verbose_name='الطلب')
    menu_item = models.ForeignKey('restaurants.MenuItem', on_delete=models.PROTECT, related_name='order_items', verbose_name='عنصر القائمة')
    
    quantity = models.IntegerField('الكمية', default=1)
    unit_price = models.DecimalField('سعر الوحدة', max_digits=10, decimal_places=2)
    total_price = models.DecimalField('السعر الإجمالي', max_digits=10, decimal_places=2)
    
    status = models.CharField('الحالة', max_length=20, choices=STATUS_CHOICES, default='pending')
    special_instructions = models.TextField('تعليمات خاصة', blank=True, null=True)
    
    created_at = models.DateTimeField('تاريخ الإنشاء', auto_now_add=True)
    updated_at = models.DateTimeField('تاريخ التحديث', auto_now=True)
    
    class Meta:
        verbose_name = 'عنصر طلب'
        verbose_name_plural = 'عناصر الطلبات'
        ordering = ['order', 'created_at']
    
    def __str__(self):
        return f"{self.menu_item.name} x {self.quantity}"
    
    def save(self, *args, **kwargs):
        # حساب السعر الإجمالي
        self.total_price = self.quantity * self.unit_price
        super().save(*args, **kwargs)
        
        # تحديث مجموع الطلب
        order = self.order
        order.subtotal = sum(item.total_price for item in order.items.all())
        order.save()