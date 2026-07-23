from django.db import models
from django.conf import settings

class Hotel(models.Model):
    """نموذج الفندق"""
    
    STAR_CHOICES = [
        (1, '⭐'),
        (2, '⭐⭐'),
        (3, '⭐⭐⭐'),
        (4, '⭐⭐⭐⭐'),
        (5, '⭐⭐⭐⭐⭐'),
    ]
    
    name = models.CharField('اسم الفندق', max_length=200, default='فندق مايكروس')


    description = models.TextField('الوصف', blank=True, null=True)
    address = models.TextField('العنوان')
    city = models.CharField('المدينة', max_length=100)
    country = models.CharField('الدولة', max_length=100, default='مصر')
    phone = models.CharField('رقم الهاتف', max_length=20)
    email = models.EmailField('البريد الإلكتروني')
    website = models.URLField('الموقع الإلكتروني', blank=True, null=True)
    stars = models.IntegerField('التصنيف', choices=STAR_CHOICES, default=3)
    image = models.ImageField('صورة الفندق', upload_to='hotels/', blank=True, null=True)
    is_active = models.BooleanField('نشط', default=True)
    created_at = models.DateTimeField('تاريخ الإنشاء', auto_now_add=True)
    updated_at = models.DateTimeField('تاريخ التحديث', auto_now=True)
    
    class Meta:
        verbose_name = 'فندق'
        verbose_name_plural = 'الفنادق'
        ordering = ['-stars', 'name']
    
    def __str__(self):
        return f"{self.name} - {self.get_stars_display()}"
    
    def total_rooms(self):
        return self.rooms.count()
    
    def available_rooms(self):
        return self.rooms.filter(status='available').count()


class RoomType(models.Model):
    """نموذج نوع الغرفة"""
    
    name = models.CharField('نوع الغرفة', max_length=100)
    description = models.TextField('الوصف', blank=True, null=True)
    capacity = models.IntegerField('السعة (عدد الأشخاص)')
    base_price = models.DecimalField('السعر الأساسي', max_digits=10, decimal_places=2)
    image = models.ImageField('صورة نوع الغرفة', upload_to='room_types/', blank=True, null=True)
    
    # المميزات
    has_wifi = models.BooleanField('واي فاي', default=True)
    has_tv = models.BooleanField('تلفزيون', default=True)
    has_ac = models.BooleanField('تكييف', default=True)
    has_minibar = models.BooleanField('ميني بار', default=False)
    has_balcony = models.BooleanField('شرفة', default=False)
    has_sea_view = models.BooleanField('إطلالة بحرية', default=False)
    
    created_at = models.DateTimeField('تاريخ الإنشاء', auto_now_add=True)
    updated_at = models.DateTimeField('تاريخ التحديث', auto_now=True)
    
    class Meta:
        verbose_name = 'نوع غرفة'
        verbose_name_plural = 'أنواع الغرف'
        ordering = ['name']
    
    def __str__(self):
        return f"{self.name} - {self.capacity} أشخاص"


class Room(models.Model):
    """نموذج الغرفة"""
    
    STATUS_CHOICES = [
        ('available', 'متاحة'),
        ('occupied', 'محجوزة'),
        ('maintenance', 'صيانة'),
        ('cleaning', 'تنظيف'),
    ]
    
    hotel = models.ForeignKey(Hotel, on_delete=models.CASCADE, related_name='rooms', verbose_name='الفندق')
    room_type = models.ForeignKey(RoomType, on_delete=models.PROTECT, related_name='rooms', verbose_name='نوع الغرفة')
    room_number = models.CharField('رقم الغرفة', max_length=10)
    floor = models.IntegerField('الطابق')
    status = models.CharField('الحالة', max_length=20, choices=STATUS_CHOICES, default='available')
    price_per_night = models.DecimalField('السعر لليلة', max_digits=10, decimal_places=2)
    notes = models.TextField('ملاحظات', blank=True, null=True)
    last_maintenance = models.DateField('آخر صيانة', blank=True, null=True)
    created_at = models.DateTimeField('تاريخ الإنشاء', auto_now_add=True)
    updated_at = models.DateTimeField('تاريخ التحديث', auto_now=True)
    
    class Meta:
        verbose_name = 'غرفة'
        verbose_name_plural = 'الغرف'
        ordering = ['hotel', 'floor', 'room_number']
        unique_together = ['hotel', 'room_number']
    
    def __str__(self):
        return f"{self.hotel.name} - غرفة {self.room_number} ({self.room_type.name})"
    
    def is_available(self):
        return self.status == 'available'