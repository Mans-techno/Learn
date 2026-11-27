from django.contrib import admin
from .models import Category, Video, Courses

# Register your models here.


admin.site.register(Category)
admin.site.register(Video)
admin.site.register(Courses)
