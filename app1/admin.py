from django.contrib import admin

# Register your models here.
from app1.models import school

class scl_admin(admin.ModelAdmin):
    list_display=['scl_rid','scl_name']
admin.site.register(school,scl_admin)