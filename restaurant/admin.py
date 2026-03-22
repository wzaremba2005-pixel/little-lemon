from django.contrib import admin
from .models import Booking, Menu

# Rejestracja modeli w panelu admina
admin.site.register(Booking)
admin.site.register(Menu)