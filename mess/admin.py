from django.contrib import admin
from .models import ExtraItem, Booking


@admin.register(ExtraItem)
class ExtraItemAdmin(admin.ModelAdmin):
    list_display = ('name', 'meal_type', 'price', 'is_active')
    list_filter = ('meal_type', 'is_active')


@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ('user', 'item', 'date', 'quantity', 'created_at')
    list_filter = ('date', 'item__meal_type')
