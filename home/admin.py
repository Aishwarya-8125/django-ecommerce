from django.contrib import admin
from .models import Product
from .models import Category,Banner, Contact, Newsletter

admin.site.register(Product)
admin.site.register(Category)
admin.site.register(Banner)
admin.site.register(Contact)
admin.site.register(Newsletter)



