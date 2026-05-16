from django.urls import path
from . import views

app_name = 'core'
urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('contacts/', views.contacts, name='contacts'),
    path('teacher/<int:pk>/', views.teacher_detail, name='teacher_detail'),
    path('teachers/', views.teachers_list, name='teachers'),
    path('applicants/<slug:slug>/', views.applicant_page, name='applicant_page'),
]
