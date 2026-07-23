from django.contrib import admin
from .models import Hotel, RoomType, Room

@admin.register(Hotel)
class HotelAdmin(admin.ModelAdmin):
    list_display = ['name', 'city', 'stars', 'phone', 'total_rooms', 'available_rooms', 'is_active']
    list_filter = ['stars', 'city', 'is_active']
    search_fields = ['name', 'city', 'address', 'phone', 'email']
    list_editable = ['is_active']

@admin.register(RoomType)
class RoomTypeAdmin(admin.ModelAdmin):
    list_display = ['name', 'capacity', 'base_price', 'has_wifi', 'has_tv', 'has_ac', 'has_minibar', 'has_balcony', 'has_sea_view']
    list_filter = ['capacity', 'has_wifi', 'has_tv', 'has_ac', 'has_minibar', 'has_balcony', 'has_sea_view']
    search_fields = ['name', 'description']

@admin.register(Room)
class RoomAdmin(admin.ModelAdmin):
    list_display = ['room_number', 'hotel', 'room_type', 'floor', 'status', 'price_per_night', 'is_available']
    list_filter = ['hotel', 'room_type', 'status', 'floor']
    search_fields = ['room_number', 'hotel__name', 'room_type__name']
    list_editable = ['status']