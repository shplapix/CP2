from django.contrib import admin
from .models import Subject, ClassGroup, Schedule, Grade

@admin.register(Grade)
class GradeAdmin(admin.ModelAdmin):
    list_display = ('student', 'subject', 'score', 'date')
    list_filter = ('subject', 'date')
    search_fields = ('student__user__last_name', 'student__user__first_name')

@admin.register(Schedule)
class ScheduleAdmin(admin.ModelAdmin):
    list_display = ('class_group', 'day', 'lesson_number', 'subject', 'teacher')
    list_filter = ('class_group', 'day')

admin.site.register(Subject)
@admin.register(ClassGroup)
class ClassGroupAdmin(admin.ModelAdmin):
    list_display = ('name', 'course_year', 'specialty', 'homeroom_teacher')
    list_filter = ('course_year', 'specialty')
