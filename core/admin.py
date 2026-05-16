from django.contrib import admin
from .models import ApplicantPage

@admin.register(ApplicantPage)
class ApplicantPageAdmin(admin.ModelAdmin):
    list_display = ('title', 'slug', 'order')
    prepopulated_fields = {'slug': ('title',)}
