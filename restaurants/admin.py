from django.contrib import admin
from .models import Restaurant, Table, MenuCategory, MenuItem

@admin.register(Restaurant)
class RestaurantAdmin(admin.ModelAdmin):
    list_display = ['name', 'hotel', 'cuisine_type', 'capacity', 'total_tables', 'available_tables', 'opening_time', 'closing_time', 'is_active']
    list_filter = ['hotel', 'cuisine_type', 'is_active']
    search_fields = ['name', 'hotel__name', 'description']
    list_editable = ['is_active']

@admin.register(Table)
class TableAdmin(admin.ModelAdmin):
    list_display = ['table_number', 'restaurant', 'capacity', 'status', 'location', 'is_available']
    list_filter = ['restaurant', 'status', 'capacity']
    search_fields = ['table_number', 'restaurant__name', 'location']
    list_editable = ['status']

@admin.register(MenuCategory)
class MenuCategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'restaurant', 'order', 'is_active']
    list_filter = ['restaurant', 'is_active']
    search_fields = ['name', 'restaurant__name']
    list_editable = ['order', 'is_active']

@admin.register(MenuItem)
class MenuItemAdmin(admin.ModelAdmin):
    list_display = ['name', 'category', 'price', 'preparation_time', 'is_vegetarian', 'is_spicy', 'is_available', 'is_featured']
    list_filter = ['category__restaurant', 'category', 'is_vegetarian', 'is_spicy', 'is_available', 'is_featured']
    search_fields = ['name', 'description', 'category__name']
    list_editable = ['is_available', 'is_featured']