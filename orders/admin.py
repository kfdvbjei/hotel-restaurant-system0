from django.contrib import admin
from .models import Order, OrderItem

class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 1
    readonly_fields = ['total_price']

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ['order_number', 'customer_name', 'order_type', 'subtotal', 'total_amount', 'status', 'payment_status', 'created_at']
    list_filter = ['status', 'payment_status', 'order_type', 'created_at']
    search_fields = ['order_number', 'customer_name', 'customer_phone', 'customer_room']
    list_editable = ['status', 'payment_status']
    readonly_fields = ['order_number', 'subtotal', 'total_amount', 'created_at', 'updated_at']
    inlines = [OrderItemInline]
    
    fieldsets = (
        ('معلومات الطلب', {
            'fields': ('order_number', 'order_type', 'table_reservation', 'room_booking', 'status', 'payment_status')
        }),
        ('معلومات العميل', {
            'fields': ('customer_name', 'customer_phone', 'customer_room')
        }),
        ('المالية', {
            'fields': ('subtotal', 'tax', 'service_charge', 'discount', 'total_amount')
        }),
        ('معلومات إضافية', {
            'fields': ('special_instructions', 'notes', 'created_by', 'waiter', 'created_at', 'updated_at')
        }),
    )

@admin.register(OrderItem)
class OrderItemAdmin(admin.ModelAdmin):
    list_display = ['order', 'menu_item', 'quantity', 'unit_price', 'total_price', 'status']
    list_filter = ['status', 'order__status']
    search_fields = ['order__order_number', 'menu_item__name']
    list_editable = ['status']
    readonly_fields = ['total_price']