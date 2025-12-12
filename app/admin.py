from django.contrib import admin
from .models import Item
# Register your models here.
# class ItemAdmin(admin.ModelAdmin):
#     list_display = ('id', 'name', 'price', 'gst', 'created_at')
#     list_display_links = ('id', 'name')
#     search_fields = ('name',)
#     list_filter = ('gst',)