from django.contrib import admin
from .models import RoomBooking, TableReservation

@admin.register(RoomBooking)
class RoomBookingAdmin(admin.ModelAdmin):
    list_display = ['booking_number', 'guest_name', 'room', 'check_in_date', 'check_out_date', 'total_nights', 'total_amount', 'paid_amount', 'status', 'payment_status']
    list_filter = ['status', 'payment_status', 'check_in_date', 'room__hotel']
    search_fields = ['booking_number', 'guest_name', 'guest_email', 'guest_phone', 'guest_national_id']
    list_editable = ['status', 'payment_status']
    readonly_fields = ['booking_number', 'total_nights', 'total_amount', 'created_at', 'updated_at']
    
    fieldsets = (
        ('معلومات الحجز', {
            'fields': ('booking_number', 'room', 'status', 'payment_status')
        }),
        ('معلومات النزيل', {
            'fields': ('guest_name', 'guest_email', 'guest_phone', 'guest_national_id', 'number_of_guests')
        }),
        ('التواريخ', {
            'fields': ('check_in_date', 'check_out_date', 'actual_check_in', 'actual_check_out', 'total_nights')
        }),
        ('المالية', {
            'fields': ('price_per_night', 'discount', 'total_amount', 'paid_amount')
        }),
        ('معلومات إضافية', {
            'fields': ('special_requests', 'notes', 'created_by', 'created_at', 'updated_at')
        }),
    )

@admin.register(TableReservation)
class TableReservationAdmin(admin.ModelAdmin):
    list_display = ['reservation_number', 'customer_name', 'table', 'reservation_date', 'reservation_time', 'number_of_guests', 'duration', 'status']
    list_filter = ['status', 'reservation_date', 'table__restaurant']
    search_fields = ['reservation_number', 'customer_name', 'customer_phone', 'customer_email']
    list_editable = ['status']
    readonly_fields = ['reservation_number', 'created_at', 'updated_at']