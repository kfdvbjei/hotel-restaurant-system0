from django.contrib import admin
from .models import Payment, Invoice

@admin.register(Payment)
class PaymentAdmin(admin.ModelAdmin):
    list_display = ['payment_number', 'payment_type', 'amount', 'currency', 'payment_method', 'status', 'payment_date']
    list_filter = ['status', 'payment_method', 'payment_type', 'payment_date']
    search_fields = ['payment_number', 'transaction_id', 'receipt_number']
    list_editable = ['status']
    readonly_fields = ['payment_number', 'payment_date', 'completed_at', 'created_at', 'updated_at']
    
    fieldsets = (
        ('معلومات الدفع', {
            'fields': ('payment_number', 'payment_type', 'room_booking', 'order', 'status')
        }),
        ('المبالغ', {
            'fields': ('amount', 'currency')
        }),
        ('طريقة الدفع', {
            'fields': ('payment_method', 'card_last_four', 'card_type', 'transaction_id', 'bank_name')
        }),
        ('التواريخ', {
            'fields': ('payment_date', 'completed_at')
        }),
        ('معلومات إضافية', {
            'fields': ('notes', 'receipt_number', 'processed_by', 'created_at', 'updated_at')
        }),
    )

@admin.register(Invoice)
class InvoiceAdmin(admin.ModelAdmin):
    list_display = ['invoice_number', 'customer_name', 'subtotal', 'total_amount', 'status', 'issue_date', 'due_date']
    list_filter = ['status', 'issue_date']
    search_fields = ['invoice_number', 'customer_name', 'customer_email', 'customer_phone']
    list_editable = ['status']
    readonly_fields = ['invoice_number', 'total_amount', 'created_at', 'updated_at']
    
    fieldsets = (
        ('معلومات الفاتورة', {
            'fields': ('invoice_number', 'room_booking', 'order', 'status')
        }),
        ('معلومات العميل', {
            'fields': ('customer_name', 'customer_email', 'customer_phone', 'customer_address')
        }),
        ('المبالغ', {
            'fields': ('subtotal', 'tax', 'discount', 'total_amount')
        }),
        ('التواريخ', {
            'fields': ('issue_date', 'due_date', 'paid_date')
        }),
        ('معلومات إضافية', {
            'fields': ('notes', 'issued_by', 'created_at', 'updated_at')
        }),
    )