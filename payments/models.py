from django.db import models
from django.conf import settings

class Payment(models.Model):
    """نموذج الدفع"""
    
    PAYMENT_METHOD_CHOICES = [
        ('cash', 'نقدي'),
        ('credit_card', 'بطاقة ائتمان'),
        ('debit_card', 'بطاقة خصم'),
        ('bank_transfer', 'تحويل بنكي'),
        ('mobile_wallet', 'محفظة إلكترونية'),
    ]
    
    STATUS_CHOICES = [
        ('pending', 'قيد الانتظار'),
        ('completed', 'مكتمل'),
        ('failed', 'فشل'),
        ('refunded', 'مسترد'),
        ('cancelled', 'ملغي'),
    ]
    
    PAYMENT_TYPE_CHOICES = [
        ('room_booking', 'حجز غرفة'),
        ('order', 'طلب'),
        ('other', 'أخرى'),
    ]
    
    # معلومات الدفع
    payment_number = models.CharField('رقم الدفع', max_length=20, unique=True, blank=True)
    payment_type = models.CharField('نوع الدفع', max_length=20, choices=PAYMENT_TYPE_CHOICES)
    
    # الربط بالحجوزات والطلبات
    room_booking = models.ForeignKey('bookings.RoomBooking', on_delete=models.SET_NULL, null=True, blank=True, related_name='payments', verbose_name='حجز الغرفة')
    order = models.ForeignKey('orders.Order', on_delete=models.SET_NULL, null=True, blank=True, related_name='payments', verbose_name='الطلب')
    
    # المبالغ
    amount = models.DecimalField('المبلغ', max_digits=10, decimal_places=2)
    currency = models.CharField('العملة', max_length=3, default='EGP')
    
    # طريقة الدفع
    payment_method = models.CharField('طريقة الدفع', max_length=20, choices=PAYMENT_METHOD_CHOICES)
    
    # معلومات البطاقة (إذا كانت بطاقة)
    card_last_four = models.CharField('آخر 4 أرقام من البطاقة', max_length=4, blank=True, null=True)
    card_type = models.CharField('نوع البطاقة', max_length=20, blank=True, null=True)
    
    # معلومات التحويل البنكي
    transaction_id = models.CharField('رقم المعاملة', max_length=100, blank=True, null=True)
    bank_name = models.CharField('اسم البنك', max_length=100, blank=True, null=True)
    
    # الحالة
    status = models.CharField('الحالة', max_length=20, choices=STATUS_CHOICES, default='pending')
    
    # التواريخ
    payment_date = models.DateTimeField('تاريخ الدفع', auto_now_add=True)
    completed_at = models.DateTimeField('تاريخ الاكتمال', blank=True, null=True)
    
    # معلومات إضافية
    notes = models.TextField('ملاحظات', blank=True, null=True)
    receipt_number = models.CharField('رقم الإيصال', max_length=50, blank=True, null=True)
    
    # المستخدم المسؤول
    processed_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True, related_name='payments_processed', verbose_name='تمت المعالجة بواسطة')
    
    created_at = models.DateTimeField('تاريخ الإنشاء', auto_now_add=True)
    updated_at = models.DateTimeField('تاريخ التحديث', auto_now=True)
    
    class Meta:
        verbose_name = 'دفع'
        verbose_name_plural = 'المدفوعات'
        ordering = ['-payment_date']
    
    def __str__(self):
        return f"دفع {self.payment_number} - {self.amount} {self.currency}"
    
    def save(self, *args, **kwargs):
        if not self.payment_number:
            import random
            self.payment_number = f"PAY{random.randint(100000, 999999)}"
        
        # تحديث تاريخ الاكتمال
        if self.status == 'completed' and not self.completed_at:
            from django.utils import timezone
            self.completed_at = timezone.now()
        
        super().save(*args, **kwargs)


class Invoice(models.Model):
    """نموذج الفاتورة"""
    
    STATUS_CHOICES = [
        ('draft', 'مسودة'),
        ('issued', 'صادرة'),
        ('paid', 'مدفوعة'),
        ('cancelled', 'ملغاة'),
    ]
    
    # معلومات الفاتورة
    invoice_number = models.CharField('رقم الفاتورة', max_length=20, unique=True, blank=True)
    
    # الربط بالحجوزات والطلبات
    room_booking = models.ForeignKey('bookings.RoomBooking', on_delete=models.SET_NULL, null=True, blank=True, related_name='invoices', verbose_name='حجز الغرفة')
    order = models.ForeignKey('orders.Order', on_delete=models.SET_NULL, null=True, blank=True, related_name='invoices', verbose_name='الطلب')
    
    # معلومات العميل
    customer_name = models.CharField('اسم العميل', max_length=200)
    customer_email = models.EmailField('البريد الإلكتروني', blank=True, null=True)
    customer_phone = models.CharField('رقم الهاتف', max_length=20, blank=True, null=True)
    customer_address = models.TextField('العنوان', blank=True, null=True)
    
    # المبالغ
    subtotal = models.DecimalField('المجموع الفرعي', max_digits=10, decimal_places=2)
    tax = models.DecimalField('الضريبة', max_digits=10, decimal_places=2, default=0)
    discount = models.DecimalField('الخصم', max_digits=10, decimal_places=2, default=0)
    total_amount = models.DecimalField('المبلغ الإجمالي', max_digits=10, decimal_places=2)
    
    # الحالة
    status = models.CharField('الحالة', max_length=20, choices=STATUS_CHOICES, default='draft')
    
    # التواريخ
    issue_date = models.DateField('تاريخ الإصدار')
    due_date = models.DateField('تاريخ الاستحقاق', blank=True, null=True)
    paid_date = models.DateField('تاريخ الدفع', blank=True, null=True)
    
    # معلومات إضافية
    notes = models.TextField('ملاحظات', blank=True, null=True)
    
    # المستخدم المسؤول
    issued_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True, related_name='invoices_issued', verbose_name='تم الإصدار بواسطة')
    
    created_at = models.DateTimeField('تاريخ الإنشاء', auto_now_add=True)
    updated_at = models.DateTimeField('تاريخ التحديث', auto_now=True)
    
    class Meta:
        verbose_name = 'فاتورة'
        verbose_name_plural = 'الفواتير'
        ordering = ['-issue_date']
    
    def __str__(self):
        return f"فاتورة {self.invoice_number} - {self.customer_name}"
    
    def save(self, *args, **kwargs):
        if not self.invoice_number:
            import random
            self.invoice_number = f"INV{random.randint(100000, 999999)}"
        
        # حساب المبلغ الإجمالي
        self.total_amount = self.subtotal + self.tax - self.discount
        
        super().save(*args, **kwargs)