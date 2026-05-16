from django.shortcuts import render, get_object_or_404
from news.models import News, Announcement
from accounts.models import TeacherProfile, StudentProfile
from academics.models import ClassGroup
from .models import ApplicantPage

def home(request):
    latest_news = News.objects.all()[:3]
    announcements = Announcement.objects.filter(is_active=True)[:5]
    return render(request, 'core/home.html', {
        'news_list': latest_news,
        'announcements': announcements
    })

def about(request):
    teachers = TeacherProfile.objects.all()
    # Sort roughly: Rector first
    teachers = sorted(teachers, key=lambda t: 0 if 'Ректор' in t.position else 1)
    return render(request, 'core/about.html', {'teachers': teachers})

def contacts(request):
    return render(request, 'core/contacts.html')

def teacher_detail(request, pk):
    teacher = get_object_or_404(TeacherProfile, pk=pk)
    managed_groups = ClassGroup.objects.filter(homeroom_teacher=teacher.user)
    
    groups_data = []
    for group in managed_groups:
        students = StudentProfile.objects.filter(class_group=group).select_related('user').order_by('user__last_name')
        groups_data.append({'group': group, 'students': students})
        
    return render(request, 'core/teacher_detail.html', {
        'teacher': teacher,
        'groups_data': groups_data
    })

def teachers_list(request):
    teachers = TeacherProfile.objects.all()
    return render(request, 'core/teachers.html', {'teachers': teachers})

def applicant_page(request, slug):
    page = get_object_or_404(ApplicantPage, slug=slug)
    return render(request, 'core/applicant_page.html', {'page': page})
