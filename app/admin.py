# from django.contrib import admin
# from app.models import *

# # Register your models here.

# admin.site.register(menu)

from django.contrib import admin
from app.models import *

# Register your models here.

admin.site.register(menu)
class OrderAdmin(admin.ModelAdmin):
    list_display = ('product', 'order_email', 'order_number', 'order_date', 'status')
    list_filter = ('status',)
admin.site.register(Order, OrderAdmin)
admin.site.register(ContactMessage)
