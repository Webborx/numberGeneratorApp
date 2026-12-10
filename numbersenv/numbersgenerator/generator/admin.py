from django.contrib import admin
from .models import numb

# Register your models here.

class memberAdmin(admin.ModelAdmin):
 list_display=("Areacode","countrycode","inputnumb",)
admin.site.register(numb)
