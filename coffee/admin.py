from django.contrib import admin
from django.contrib.auth.admin import GroupAdmin, UserAdmin
from django.contrib.auth.models import Group, User
from django.utils.html import format_html

from cafe.admin import hushbrew_admin_site
from .models import CartItem, Coffee, Order, OrderItem


hushbrew_admin_site.register(Group, GroupAdmin)
hushbrew_admin_site.register(User, UserAdmin)


class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 0
    readonly_fields = ('subtotal',)


@admin.register(Coffee, site=hushbrew_admin_site)
class CoffeeAdmin(admin.ModelAdmin):
    list_display = ('name', 'price', 'quantity', 'category', 'temperature')
    list_filter = ('category', 'temperature')
    search_fields = ('name', 'description')
    fields = ['name', 'price', 'quantity', 'description', 'image', 'category', 'temperature']


@admin.register(Order, site=hushbrew_admin_site)
class OrderAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'total_price', 'payment_status', 'payment_method', 'status', 'created_at')
    list_filter = ('status', 'payment_status', 'payment_method', 'created_at')
    search_fields = ('id', 'user__username', 'user__email')
    ordering = ('-created_at',)
    readonly_fields = ('created_at', 'updated_at')
    inlines = (OrderItemInline,)
    list_editable = ('status', 'payment_status')
    actions = ('mark_preparing', 'mark_ready', 'mark_completed', 'mark_paid')

    @admin.action(description='Mark selected orders as preparing')
    def mark_preparing(self, request, queryset):
        queryset.update(status='preparing')

    @admin.action(description='Mark selected orders as ready')
    def mark_ready(self, request, queryset):
        queryset.update(status='ready')

    @admin.action(description='Mark selected orders as completed')
    def mark_completed(self, request, queryset):
        queryset.update(status='completed')

    @admin.action(description='Mark selected payments as done')
    def mark_paid(self, request, queryset):
        queryset.update(payment_status='paid')


@admin.register(CartItem, site=hushbrew_admin_site)
class CartItemAdmin(admin.ModelAdmin):
    list_display = ('product', 'quantity', 'session_key')
    list_filter = ('product',)
    search_fields = ('session_key', 'product__name')
    