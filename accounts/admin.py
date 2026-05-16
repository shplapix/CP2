from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import CustomUser, TeacherProfile, StudentProfile

class CustomUserAdmin(UserAdmin):
    fieldsets = UserAdmin.fieldsets + (
        ('Ролі в школі', {'fields': ('is_student', 'is_teacher')}),
    )
    list_display = ['username', 'email', 'first_name', 'last_name', 'is_student', 'is_teacher']

admin.site.register(CustomUser, CustomUserAdmin)
admin.site.register(TeacherProfile)

@admin.register(StudentProfile)
class StudentProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'course_year', 'class_group', 'average_score')
    list_filter = ('course_year', 'class_group')
