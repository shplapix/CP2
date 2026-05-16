from django.urls import path
from . import views

app_name = 'academics'

urlpatterns = [
    # Schedule
    path('schedule/', views.course_list, name='course_list'),
    path('schedule/<int:course_year>/', views.course_groups, name='course_groups'),
    path('schedule/group/<int:group_id>/', views.group_schedule, name='group_schedule'),
    # Scholarship
    path('scholarship/', views.scholarship_course_list, name='scholarship_list'),
    path('scholarship/<int:course_year>/', views.scholarship_course_groups, name='scholarship_course_groups'),
    path('scholarship/group/<int:group_id>/', views.scholarship_group, name='scholarship_group'),
]
