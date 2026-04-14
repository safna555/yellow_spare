from django.contrib import admin
from .models import Product, Blog, Popular


class ProductAdmin(admin.ModelAdmin):
    list_display = ('id', 'title', 'slug', 'created_at')
    prepopulated_fields = {'slug': ('title',)}


admin.site.register(Product, ProductAdmin)
admin.site.register(Blog)


@admin.register(Popular)
class PopularAdmin(admin.ModelAdmin):
    list_display = ['product', 'created_at']