
from django.contrib import admin
from .models import (
    Customer,
    CycleProduct,
    SparePart,
    ServiceBooking,
    StockTransaction
)


@admin.register(Customer)
class CustomerAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'phone', 'created_at')
    search_fields = ('name', 'phone')


@admin.register(CycleProduct)
class CycleProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'brand', 'price', 'is_active')
    search_fields = ('name', 'brand')
    list_filter = ('is_active',)


@admin.register(SparePart)
class SparePartAdmin(admin.ModelAdmin):
    list_display = (
        'name', 'sku', 'quantity',
        'reorder_level', 'price'
    )
    search_fields = ('name', 'sku')


@admin.register(ServiceBooking)
class ServiceBookingAdmin(admin.ModelAdmin):
    list_display = (
        'token',
        'customer',
        'cycle_identifier',
        'status',
        'booking_date'
    )
    search_fields = (
        'token',
        'customer__name',
        'customer__phone',
        'cycle_identifier'
    )
    list_filter = ('status', 'booking_date')
    readonly_fields = ('token', 'booking_date')


@admin.register(StockTransaction)
class StockTransactionAdmin(admin.ModelAdmin):
    list_display = (
        'spare_part',
        'transaction_type',
        'quantity',
        'created_at'
    )
    list_filter = ('transaction_type', 'created_at')
    search_fields = ('spare_part__name',)
