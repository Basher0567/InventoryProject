from django.contrib import admin
from .models import (
    User,
    UserProfile,
    CustomerCategory,
    Customer,
    Product,
    Invoice,
    InvoiceItem
)

# Register your models here.

admin.site.register(User)
admin.site.register(UserProfile)
admin.site.register(CustomerCategory)
admin.site.register(Customer)
admin.site.register(Product)
admin.site.register(Invoice)
admin.site.register(InvoiceItem)