from django.contrib import admin
from .models import Product,OrderList


# Register your models here.

class ProductAdmin(admin.ModelAdmin):
    list_display = ('product_name','product_price')
    search_fields = ('product_name',)
    list_filter = ('product_name',)


admin.site.register(Product,ProductAdmin)



class OrderListAdmin(admin.ModelAdmin):
    list_display = ('product_name','product_price')
    search_fields = ('product_name',)
    list_filter = ('product_name',)

admin.site.register(OrderList,OrderListAdmin)