from django.db import models
from hotels.models import Hotel

class Restaurant(models.Model):
    """نموذج المطعم"""
    
    CUISINE_CHOICES = [
        ('egyptian', 'مصري'),
        ('italian', 'إيطالي'),
        ('chinese', 'صيني'),
        ('indian', 'هندي'),
        ('seafood', 'مأكولات بحرية'),
        ('grill', 'مشويات'),
        ('fast_food', 'وجبات سريعة'),
        ('international', 'عالمي'),
    ]
    
    hotel = models.ForeignKey(Hotel, on_delete=models.CASCADE, related_name='restaurants', verbose_name='الفندق')
    name = models.CharField('اسم المطعم', max_length=200, default='مطعم مايكروس')
    description = models.TextField('الوصف', blank=True, null=True)
    cuisine_type = models.CharField('نوع المطبخ', max_length=50, choices=CUISINE_CHOICES, default='international')
    capacity = models.IntegerField('السعة (عدد الأشخاص)', default=50)
    phone = models.CharField('رقم الهاتف', max_length=20, blank=True, null=True)
    opening_time = models.TimeField('وقت الفتح', default='08:00')
    closing_time = models.TimeField('وقت الإغلاق', default='23:00')
    image = models.ImageField('صورة المطعم', upload_to='restaurants/', blank=True, null=True)
    is_active = models.BooleanField('نشط', default=True)
    created_at = models.DateTimeField('تاريخ الإنشاء', auto_now_add=True)
    updated_at = models.DateTimeField('تاريخ التحديث', auto_now=True)
    
    class Meta:
        verbose_name = 'مطعم'
        verbose_name_plural = 'المطاعم'
        ordering = ['hotel', 'name']
    
    def __str__(self):
        return f"{self.name} - {self.hotel.name}"
    
    def total_tables(self):
        return self.tables.count()
    
    def available_tables(self):
        return self.tables.filter(status='available').count()


class Table(models.Model):
    """نموذج الطاولة"""
    
    STATUS_CHOICES = [
        ('available', 'متاحة'),
        ('occupied', 'محجوزة'),
        ('reserved', 'محجوزة مسبقاً'),
        ('maintenance', 'صيانة'),
    ]
    
    restaurant = models.ForeignKey(Restaurant, on_delete=models.CASCADE, related_name='tables', verbose_name='المطعم')
    table_number = models.CharField('رقم الطاولة', max_length=10)
    capacity = models.IntegerField('السعة (عدد الأشخاص)')
    status = models.CharField('الحالة', max_length=20, choices=STATUS_CHOICES, default='available')
    location = models.CharField('الموقع', max_length=100, blank=True, null=True, help_text='مثال: بجانب النافذة، في الزاوية')
    notes = models.TextField('ملاحظات', blank=True, null=True)
    created_at = models.DateTimeField('تاريخ الإنشاء', auto_now_add=True)
    updated_at = models.DateTimeField('تاريخ التحديث', auto_now=True)
    
    class Meta:
        verbose_name = 'طاولة'
        verbose_name_plural = 'الطاولات'
        ordering = ['restaurant', 'table_number']
        unique_together = ['restaurant', 'table_number']
    
    def __str__(self):
        return f"{self.restaurant.name} - طاولة {self.table_number}"
    
    def is_available(self):
        return self.status == 'available'


class MenuCategory(models.Model):
    """نموذج فئة القائمة"""
    
    restaurant = models.ForeignKey(Restaurant, on_delete=models.CASCADE, related_name='menu_categories', verbose_name='المطعم')
    name = models.CharField('اسم الفئة', max_length=100)
    description = models.TextField('الوصف', blank=True, null=True)
    order = models.IntegerField('الترتيب', default=0)
    is_active = models.BooleanField('نشط', default=True)
    created_at = models.DateTimeField('تاريخ الإنشاء', auto_now_add=True)
    updated_at = models.DateTimeField('تاريخ التحديث', auto_now=True)
    
    class Meta:
        verbose_name = 'فئة قائمة'
        verbose_name_plural = 'فئات القوائم'
        ordering = ['restaurant', 'order', 'name']
    
    def __str__(self):
        return f"{self.restaurant.name} - {self.name}"


class MenuItem(models.Model):
    """نموذج عنصر القائمة"""
    
    category = models.ForeignKey(MenuCategory, on_delete=models.CASCADE, related_name='items', verbose_name='الفئة')
    name = models.CharField('اسم الطبق', max_length=200)
    description = models.TextField('الوصف', blank=True, null=True)
    price = models.DecimalField('السعر', max_digits=10, decimal_places=2)
    image = models.ImageField('صورة الطبق', upload_to='menu_items/', blank=True, null=True)
    preparation_time = models.IntegerField('وقت التحضير (بالدقائق)', default=15)
    calories = models.IntegerField('السعرات الحرارية', blank=True, null=True)
    
    # الخصائص
    is_vegetarian = models.BooleanField('نباتي', default=False)
    is_spicy = models.BooleanField('حار', default=False)
    is_available = models.BooleanField('متاح', default=True)
    is_featured = models.BooleanField('مميز', default=False)
    
    order = models.IntegerField('الترتيب', default=0)
    created_at = models.DateTimeField('تاريخ الإنشاء', auto_now_add=True)
    updated_at = models.DateTimeField('تاريخ التحديث', auto_now=True)
    
    class Meta:
        verbose_name = 'عنصر قائمة'
        verbose_name_plural = 'عناصر القوائم'
        ordering = ['category', 'order', 'name']
    
    def __str__(self):
        return f"{self.name} - {self.price} جنيه"