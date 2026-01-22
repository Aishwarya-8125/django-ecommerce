from django.contrib import admin
from .models import Cart, CartItem, Order, OrderItem

admin.site.register(OrderItem)
class CartItemInline(admin.TabularInline):
    model = CartItem
    extra = 0


@admin.register(Cart)
class CartAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'created_at')
    inlines = [CartItemInline]

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'user',
        'total_price',
        'status',
        'payment_method',
        'payment_status',
        'ordered_at'
    )

    list_filter = ('status', 'payment_status', 'payment_method')

    search_fields = ('user__username', 'transaction_id')

    list_editable = ('status', 'payment_status')

    ordering = ('-ordered_at',)

    list_editable = ('status', 'payment_status')




