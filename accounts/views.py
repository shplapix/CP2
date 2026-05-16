from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.decorators import login_required
from academics.models import Schedule

def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            if user.is_teacher:
                return redirect('accounts:teacher_dashboard')
            elif user.is_student:
                return redirect('accounts:student_dashboard')
            else:
                return redirect('core:home')
    else:
        form = AuthenticationForm(request)
    return render(request, 'accounts/login.html', {'form': form})

def logout_view(request):
    logout(request)
    return redirect('core:home')

@login_required
def student_dashboard(request):
    if not request.user.is_student:
        return redirect('core:home')
    
    schedule_by_day = []
    grades = []
    profile = getattr(request.user, 'student_profile', None)
    
    if profile and profile.class_group:
        days = ['1', '2', '3', '4', '5']
        day_names = {
            '1': 'Понеділок', '2': 'Вівторок', '3': 'Середа',
            '4': 'Четвер', '5': 'П\'ятниця',
        }
        for day in days:
            lessons = Schedule.objects.filter(
                class_group=profile.class_group, day=day
            ).select_related('subject', 'teacher', 'teacher__teacher_profile').order_by('lesson_number')
            if lessons.exists():
                schedule_by_day.append({
                    'day': day,
                    'day_name': day_names[day],
                    'lessons': lessons,
                })
        grades = profile.grades.select_related('subject').order_by('subject__name')

    return render(request, 'accounts/student_dashboard.html', {
        'schedule_by_day': schedule_by_day,
        'grades': grades
    })

@login_required
def teacher_dashboard(request):
    if not request.user.is_teacher:
        return redirect('core:home')
    schedule = Schedule.objects.filter(teacher=request.user).order_by('day', 'lesson_number')
    return render(request, 'accounts/teacher_dashboard.html', {'schedule': schedule})
